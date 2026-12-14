"""Parser: data/raw/*.json -> data/interactions.csv (apenas transformação, offline).

Regras de modelagem (aresta u -> v = "u age em direção a v"):
  comment  u comenta issue/PR aberta por v          peso 2  (grafo de discussões)
  close    u fecha issue aberta por v               peso 3  (gerenciamento de issues)
  review   u submete review no PR de v              peso 4  (revisão/integração)
  merge    u faz merge do PR de v                   peso 5  (revisão/integração)
  open     u abre issue/PR (sem alvo)               peso 1  -> vira PESO DE VÉRTICE

Decisões:
- Aprovação É uma review: cada submissão conta peso 4 uma única vez, qualquer
  que seja o state (APPROVED, CHANGES_REQUESTED, COMMENTED). Reviews PENDING
  (não submetidas) são ignoradas.
- Alvo de um comentário = autor do item (não os comentaristas anteriores).
- Autointerações são descartadas (laços são proibidos na biblioteca).
- Bots (type == "Bot" ou login terminado em "[bot]") são descartados.
- Contas excluídas (user nulo ou "ghost") são descartadas.
- Período filtrado pela data do EVENTO (created_at do comentário, submitted_at
  da review, closed_at, merged_at), e não pelo updated_at do item.
- event_id único por evento permite deduplicar.
"""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

WEIGHTS = {"comment": 2, "close": 3, "review": 4, "merge": 5, "open": 1}
FIELDS = ["source_login", "target_login", "type", "weight", "timestamp", "item_number", "event_id"]
# Contas de automação sem sufixo [bot] e com type == "User" (identificadas olhando os dados):
# scikit-learn-bot abre PRs de atualização de lock files e issues de falha de CI.
EXTRA_BOTS: set[str] = {"scikit-learn-bot"}


@dataclass
class ParseReport:
    kept: Counter = field(default_factory=Counter)
    discarded: Counter = field(default_factory=Counter)
    bots: set = field(default_factory=set)

    def to_dict(self) -> dict:
        return {"kept": dict(self.kept), "discarded": dict(self.discarded), "bots_removed": sorted(self.bots)}


def _load_pages(d: Path) -> list:
    out = []
    for p in sorted(d.glob("*.json")):
        data = json.loads(p.read_text())
        out.extend(data if isinstance(data, list) else [data])
    return out


def _login(user: dict | None, report: ParseReport) -> str | None:
    """Retorna o login válido, ou None se for bot/conta excluída."""
    if not user or not user.get("login") or user["login"] == "ghost":
        return None
    login = user["login"]
    if user.get("type") == "Bot" or login.endswith("[bot]") or login in EXTRA_BOTS:
        report.bots.add(login)
        return None
    return login


def _is_bot(user: dict | None) -> bool:
    login = str((user or {}).get("login", ""))
    return bool(user) and (user.get("type") == "Bot" or login.endswith("[bot]") or login in EXTRA_BOTS)


def parse(raw: Path, since: str | None = None, until: str | None = None) -> tuple[list[dict], ParseReport]:
    meta_path = raw / "meta.json"
    meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}
    since = since or meta.get("since", "0000-00-00")
    until = until or meta.get("until", "9999-99-99")
    report = ParseReport()
    rows: list[dict] = []
    seen_ids: set[str] = set()

    def in_period(ts):
        return ts is not None and since <= ts[:10] <= until

    def emit(kind, src_user, tgt_user, ts, number, event_id):
        if event_id in seen_ids:
            report.discarded["duplicate"] += 1
            return
        seen_ids.add(event_id)
        if not in_period(ts):
            report.discarded["out_of_period"] += 1
            return
        bots = [u["login"] for u in (src_user, tgt_user) if _is_bot(u)]
        if bots:
            report.bots.update(bots)
            report.discarded["bot"] += 1
            return
        src = _login(src_user, report)
        if src is None:
            report.discarded["deleted_account"] += 1
            return
        tgt = ""
        if kind != "open":
            tgt = _login(tgt_user, report)
            if tgt is None:
                report.discarded["deleted_account"] += 1
                return
            if tgt == src:
                report.discarded[f"self_{kind}"] += 1
                return
        rows.append(
            {
                "source_login": src,
                "target_login": tgt,
                "type": kind,
                "weight": WEIGHTS[kind],
                "timestamp": ts,
                "item_number": number,
                "event_id": event_id,
            }
        )
        report.kept[kind] += 1

    # Itens: autor de cada issue/PR (necessário para achar o alvo dos eventos).
    items = {it["number"]: it for it in _load_pages(raw / "issues")}
    for n, it in items.items():
        emit("open", it.get("user"), None, it.get("created_at"), n, f"open-{n}")

    # Comentários (issues e PRs).
    for c in _load_pages(raw / "issue_comments"):
        n = int(c["issue_url"].rsplit("/", 1)[1])
        item = items.get(n)
        if item is None:
            report.discarded["comment_unknown_item"] += 1
            continue
        emit("comment", c.get("user"), item.get("user"), c.get("created_at"), n, f"comment-{c['id']}")

    # Fechamento de issues (closed_by vem do detalhe da issue).
    for d in _load_pages(raw / "issue_detail"):
        if "pull_request" in d or d.get("state") != "closed":
            continue
        emit("close", d.get("closed_by"), d.get("user"), d.get("closed_at"), d["number"], f"close-{d['number']}")

    # Merge de PRs (merged_by vem do detalhe do PR).
    for d in _load_pages(raw / "pull_detail"):
        if not d.get("merged_at"):
            continue
        emit("merge", d.get("merged_by"), d.get("user"), d.get("merged_at"), d["number"], f"merge-{d['number']}")

    # Reviews: uma aresta de peso 4 por submissão.
    for p in sorted((raw / "pull_reviews").glob("*.json")):
        n = int(p.stem)
        item = items.get(n)
        if item is None:
            report.discarded["review_unknown_item"] += 1
            continue
        for r in json.loads(p.read_text()):
            if r.get("state") == "PENDING" or not r.get("submitted_at"):
                report.discarded["review_pending"] += 1
                continue
            emit("review", r.get("user"), item.get("user"), r.get("submitted_at"), n, f"review-{r['id']}")

    return rows, report


def refilter_csv(csv_path: Path) -> int:
    """Aplica EXTRA_BOTS a um interactions.csv já gerado (sem precisar do data/raw).
    Mesmo efeito de rodar o parser de novo: descarta eventos com bot em qualquer ponta."""
    with csv_path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    keep = [r for r in rows if r["source_login"] not in EXTRA_BOTS and r["target_login"] not in EXTRA_BOTS]
    removed = len(rows) - len(keep)
    write_csv(keep, csv_path)
    rep_path = csv_path.with_name("parse_report.json")
    if rep_path.exists() and removed:
        rep = json.loads(rep_path.read_text())
        for r in rows:
            if r["source_login"] in EXTRA_BOTS or r["target_login"] in EXTRA_BOTS:
                rep["kept"][r["type"]] -= 1
        rep["discarded"]["bot"] = rep["discarded"].get("bot", 0) + removed
        rep["bots_removed"] = sorted(set(rep["bots_removed"]) | EXTRA_BOTS)
        rep_path.write_text(json.dumps(rep, indent=2, ensure_ascii=False))
    return removed


def write_csv(rows: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description="Converte data/raw em data/interactions.csv")
    ap.add_argument("--raw", default="data/raw")
    ap.add_argument("--out", default="data/interactions.csv")
    ap.add_argument("--since")
    ap.add_argument("--until")
    ap.add_argument("--refiltrar", action="store_true",
                    help="só reaplica EXTRA_BOTS ao --out existente (não precisa de data/raw)")
    args = ap.parse_args(argv)
    if args.refiltrar:
        print(f"{refilter_csv(Path(args.out))} eventos com EXTRA_BOTS removidos de {args.out}")
        return
    rows, report = parse(Path(args.raw), args.since, args.until)
    write_csv(rows, Path(args.out))
    rep_path = Path(args.out).with_name("parse_report.json")
    rep_path.write_text(json.dumps(report.to_dict(), indent=2, ensure_ascii=False))
    print(f"{len(rows)} interações -> {args.out}")
    print(json.dumps(report.to_dict(), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

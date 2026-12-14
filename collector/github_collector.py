"""Coletor da API REST do GitHub (apenas rede: baixa JSON bruto para data/raw/).

Características:
- Idempotente e retomável: cada página/item é salvo em disco antes de ser
  processado; se o arquivo já existe, não é baixado de novo.
- Autenticação por token lido de GITHUB_TOKEN (nunca commitado).
- Respeita X-RateLimit-Remaining/Reset e o limite secundário (403/429 com
  Retry-After), com backoff exponencial.

Estrutura gerada:
  data/raw/meta.json
  data/raw/issues/page_0001.json         (issues + PRs, filtrados por updated_at >= since)
  data/raw/issue_comments/page_0001.json (comentários em issues e PRs)
  data/raw/issue_detail/<n>.json         (issues fechadas: campo closed_by)
  data/raw/pull_detail/<n>.json          (PRs mergeados: campo merged_by)
  data/raw/pull_reviews/<n>.json         (reviews de cada PR)

Decisão: comentários inline de revisão (/pulls/comments) NÃO são coletados,
porque pertencem a uma review já contada no grafo de revisão (evita contagem dupla).

Uso:
  export GITHUB_TOKEN=...
  python -m collector.github_collector --since 2025-12-01 --until 2026-11-30
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

API = "https://api.github.com"
DEFAULT_REPO = "scikit-learn/scikit-learn"


class GitHubClient:
    def __init__(self, token: str | None, max_retries: int = 6):
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "tp-grafos-collector",
            }
        )
        if token:
            self.session.headers["Authorization"] = f"Bearer {token}"
        self.max_retries = max_retries
        self.calls = 0

    def get(self, url: str, params: dict | None = None) -> requests.Response:
        backoff = 2.0
        for attempt in range(self.max_retries):
            resp = self.session.get(url, params=params, timeout=60)
            self.calls += 1
            if resp.status_code == 200:
                self._respect_primary_limit(resp)
                return resp
            if resp.status_code in (403, 429):
                wait = self._wait_time(resp, backoff)
                print(f"  limite atingido ({resp.status_code}); aguardando {wait:.0f}s", file=sys.stderr)
                time.sleep(wait)
                backoff *= 2
                continue
            if resp.status_code >= 500:
                time.sleep(backoff)
                backoff *= 2
                continue
            resp.raise_for_status()
        raise RuntimeError(f"falha após {self.max_retries} tentativas: {url}")

    @staticmethod
    def _wait_time(resp: requests.Response, backoff: float) -> float:
        if "Retry-After" in resp.headers:
            return float(resp.headers["Retry-After"])
        if resp.headers.get("X-RateLimit-Remaining") == "0":
            reset = int(resp.headers.get("X-RateLimit-Reset", time.time() + 60))
            return max(reset - time.time(), 0) + 5
        return backoff

    @staticmethod
    def _respect_primary_limit(resp: requests.Response) -> None:
        remaining = resp.headers.get("X-RateLimit-Remaining")
        if remaining is not None and int(remaining) < 5:
            reset = int(resp.headers.get("X-RateLimit-Reset", time.time() + 60))
            wait = max(reset - time.time(), 0) + 5
            print(f"  cota quase esgotada; dormindo {wait:.0f}s até o reset", file=sys.stderr)
            time.sleep(wait)


def _save(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False))
    tmp.replace(path)  # escrita atômica: arquivo parcial nunca é confundido com completo


def collect_paginated(client: GitHubClient, url: str, params: dict, outdir: Path) -> list:
    """Baixa todas as páginas (per_page=100), salvando cada uma em outdir."""
    items = []
    page = 1
    while True:
        path = outdir / f"page_{page:04d}.json"
        if path.exists():
            data = json.loads(path.read_text())
        else:
            resp = client.get(url, {**params, "per_page": 100, "page": page})
            data = resp.json()
            _save(path, data)
            print(f"  {outdir.name} página {page}: {len(data)} itens")
        items.extend(data)
        if len(data) < 100:
            return items
        page += 1


def collect_all_pages(client: GitHubClient, url: str) -> list:
    out, page = [], 1
    while True:
        data = client.get(url, {"per_page": 100, "page": page}).json()
        out.extend(data)
        if len(data) < 100:
            return out
        page += 1


def in_period(ts: str | None, since: str, until: str) -> bool:
    return ts is not None and since <= ts[:10] <= until


def collect(repo: str, since: str, until: str, raw: Path, token: str | None) -> None:
    client = GitHubClient(token)
    base = f"{API}/repos/{repo}"
    since_iso = f"{since}T00:00:00Z"
    _save(
        raw / "meta.json",
        {"repo": repo, "since": since, "until": until, "collected_at": datetime.now(timezone.utc).isoformat()},
    )

    print("[1/4] issues e PRs")
    issues = collect_paginated(client, f"{base}/issues", {"state": "all", "since": since_iso}, raw / "issues")
    print("[2/4] comentários")
    collect_paginated(client, f"{base}/issues/comments", {"since": since_iso}, raw / "issue_comments")

    print("[3/4] detalhes de issues fechadas e PRs mergeados")
    pendentes = []
    for it in issues:
        n = it["number"]
        if "pull_request" in it:
            if in_period((it["pull_request"] or {}).get("merged_at"), since, until):
                pendentes.append((raw / "pull_detail" / f"{n}.json", f"{base}/pulls/{n}"))
        elif it.get("state") == "closed" and in_period(it.get("closed_at"), since, until):
            pendentes.append((raw / "issue_detail" / f"{n}.json", f"{base}/issues/{n}"))
    ja_baixados = sum(p.exists() for p, _ in pendentes)
    print(f"  {len(pendentes)} itens no total, {ja_baixados} já baixados antes")
    for i, (p, url) in enumerate(pendentes, 1):
        if not p.exists():
            _save(p, client.get(url).json())
        if i % 100 == 0 or i == len(pendentes):
            print(f"  detalhes: {i}/{len(pendentes)}")

    print("[4/4] reviews de PRs")
    prs = [it for it in issues if "pull_request" in it]
    for i, it in enumerate(prs, 1):
        p = raw / "pull_reviews" / f"{it['number']}.json"
        if not p.exists():
            _save(p, collect_all_pages(client, f"{base}/pulls/{it['number']}/reviews"))
        if i % 100 == 0 or i == len(prs):
            print(f"  reviews: {i}/{len(prs)} PRs")

    print(f"Concluído. Chamadas à API nesta execução: {client.calls}")


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", default=DEFAULT_REPO)
    ap.add_argument("--since", required=True, help="AAAA-MM-DD (inclusive)")
    ap.add_argument("--until", required=True, help="AAAA-MM-DD (inclusive)")
    ap.add_argument("--raw", default="data/raw")
    args = ap.parse_args(argv)
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print("AVISO: GITHUB_TOKEN não definido; limite de 60 req/h.", file=sys.stderr)
    collect(args.repo, args.since, args.until, Path(args.raw), token)


if __name__ == "__main__":
    main()

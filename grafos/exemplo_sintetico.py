"""Gera um interactions.csv SINTÉTICO (FICTÍCIO) para ilustrar os grafos.

ATENÇÃO: nada aqui vem do scikit-learn. Os logins (mantenedor_01, contrib_07,
usuario_042...) são inventados de propósito, para nunca serem confundidos com
dados reais. Serve para:
  1) mostrar como cada grafo fica antes da coleta real;
  2) testar o pipeline de ponta a ponta com volume parecido com o real.
NÃO use estes números no relatório.

Estrutura imitada de um projeto open source grande:
- poucos mantenedores fazem quase todas as revisões, merges e fechamentos;
- contribuidores regulares abrem PRs e comentam bastante;
- usuários ocasionais abrem issues e comentam pouco;
- dois "módulos" (A e B) com mantenedores preferenciais, para que apareçam
  comunidades na propagação de rótulos.
O formato de saída é idêntico ao do parser real (parser/parse_raw.py).
"""

from __future__ import annotations

import argparse
import random
from pathlib import Path

from parser.parse_raw import WEIGHTS, write_csv


def gerar(seed: int = 2026, n_itens: int = 600) -> list[dict]:
    rng = random.Random(seed)
    mant = [f"mantenedor_{i:02d}" for i in range(1, 9)]
    contrib = [f"contrib_{i:02d}" for i in range(1, 31)]
    usuarios = [f"usuario_{i:03d}" for i in range(1, 121)]
    modulo = {u: ("A" if i % 2 else "B") for i, u in enumerate(mant + contrib)}
    mant_mod = {m: [x for x in mant if modulo[x] == m] for m in "AB"}
    contrib_mod = {m: [x for x in contrib if modulo[x] == m] for m in "AB"}

    rows: list[dict] = []
    eid = 0

    def ev(kind, src, tgt, n, dia):
        nonlocal eid
        eid += 1
        rows.append({
            "source_login": src, "target_login": tgt, "type": kind, "weight": WEIGHTS[kind],
            "timestamp": f"2026-{1 + dia // 28:02d}-{1 + dia % 28:02d}T12:00:00Z",
            "item_number": n, "event_id": f"{kind}-{eid}",
        })

    for n in range(1, n_itens + 1):
        dia = rng.randrange(0, 336)
        is_pr = rng.random() < 0.55
        if is_pr:
            autor = rng.choice(contrib) if rng.random() < 0.7 else rng.choice(mant + usuarios[:30])
        else:
            autor = rng.choice(usuarios) if rng.random() < 0.75 else rng.choice(contrib + mant)
        mod = modulo.get(autor, rng.choice("AB"))
        ev("open", autor, "", n, dia)

        # comentários: mistura de mantenedores do módulo, contribuidores e usuários
        for _ in range(rng.choice([0, 1, 1, 2, 2, 3, 4, 6])):
            r = rng.random()
            c = (rng.choice(mant_mod[mod]) if r < 0.35 else rng.choice(mant) if r < 0.42
                 else rng.choice(contrib_mod[mod]) if r < 0.70 else rng.choice(contrib) if r < 0.78
                 else rng.choice(usuarios))
            if c != autor:
                ev("comment", c, autor, n, dia)

        if is_pr:
            # scikit-learn exige duas aprovações: 1 a 3 reviews, quase sempre de mantenedores do módulo
            revisores = rng.sample(mant_mod[mod], k=min(len(mant_mod[mod]), rng.choice([1, 2, 2, 3])))
            if rng.random() < 0.3:
                revisores.append(rng.choice(contrib))
            for rv in revisores:
                for _ in range(rng.choice([1, 1, 2])):
                    if rv != autor:
                        ev("review", rv, autor, n, dia)
            if rng.random() < 0.65:
                mg = rng.choice(revisores[:2])
                if mg in mant and mg != autor:
                    ev("merge", mg, autor, n, dia)
        elif rng.random() < 0.6:
            fech = rng.choice(mant_mod[mod]) if rng.random() < 0.8 else rng.choice(contrib)
            if fech != autor:
                ev("close", fech, autor, n, dia)
    return rows


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="grafos/exemplo_sintetico/interactions_sintetico.csv")
    ap.add_argument("--seed", type=int, default=2026)
    args = ap.parse_args(argv)
    rows = gerar(args.seed)
    write_csv(rows, Path(args.out))
    print(f"{len(rows)} interações SINTÉTICAS -> {args.out}")


if __name__ == "__main__":
    main()

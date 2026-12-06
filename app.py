"""Aplicação da Etapa 2: menu em terminal sobre a rede de colaboração.

Uso:
  python app.py                                   # menu interativo
  python app.py --csv data/interactions.csv --report   # roda tudo e sai
"""

from __future__ import annotations

import argparse
from pathlib import Path

from algorithms.analysis import analyze, print_summary
from algorithms.pagerank import pagerank
from builder.build_graphs import GraphSet, build_from_csv
from parser.parse_raw import parse, write_csv


def ensure_csv(csv_path: Path, raw: Path) -> None:
    if not csv_path.exists():
        print(f"{csv_path} não existe; gerando a partir de {raw} ...")
        rows, _ = parse(raw)
        write_csv(rows, csv_path)


def query_user(gs: GraphSet) -> None:
    login = input("login: ").strip()
    if login not in gs.index:
        print("usuário não encontrado")
        return
    v = gs.index[login]
    for name, g in gs.graphs.items():
        pr, _ = pagerank(g)
        rank = sorted(range(len(pr)), key=lambda x: -pr[x]).index(v) + 1
        print(f"  [{name}] in={g.getVertexInDegree(v)} out={g.getVertexOutDegree(v)} "
              f"PR={pr[v]:.5f} (posição {rank}/{len(pr)})")
    print(f"  itens abertos (peso do vértice): {gs.graphs['consolidado'].getVertexWeight(v):.0f}")


def menu(csv_path: Path, raw: Path, outdir: Path) -> None:
    gs: GraphSet | None = None
    while True:
        print("\n1) Carregar/construir grafos   2) |V| e |E|   3) Rodar análise completa")
        print("4) Consultar usuário            5) Exportar GEXF   0) Sair")
        op = input("> ").strip()
        if op == "0":
            return
        if op == "1":
            ensure_csv(csv_path, raw)
            gs = build_from_csv(csv_path)
            print(f"{len(gs.logins)} usuários carregados")
            continue
        if gs is None:
            print("Carregue os grafos primeiro (opção 1).")
            continue
        if op == "2":
            for name, g in gs.graphs.items():
                print(f"  {name:12s} |V| = {g.getVertexCount():5d}  |E| = {g.getEdgeCount():6d}")
        elif op == "3":
            print_summary(analyze(gs, outdir))
            print(f"\nResultados e .gexf em {outdir}/")
        elif op == "4":
            query_user(gs)
        elif op == "5":
            outdir.mkdir(parents=True, exist_ok=True)
            for name, g in gs.graphs.items():
                g.exportToGEPHI(str(outdir / f"{name}.gexf"))
            print(f"exportado para {outdir}/")


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default="data/interactions.csv")
    ap.add_argument("--raw", default="data/raw")
    ap.add_argument("--out", default="output")
    ap.add_argument("--report", action="store_true", help="roda a análise completa sem menu")
    args = ap.parse_args(argv)
    csv_path, raw, out = Path(args.csv), Path(args.raw), Path(args.out)
    if args.report:
        ensure_csv(csv_path, raw)
        print_summary(analyze(build_from_csv(csv_path), out))
    else:
        menu(csv_path, raw, out)


if __name__ == "__main__":
    main()

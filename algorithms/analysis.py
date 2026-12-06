"""Roda os dois métodos nos quatro grafos e monta as tabelas da discussão."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from builder.build_graphs import GraphSet

from .communities import label_propagation, modularity
from .pagerank import pagerank
from .stats import graph_stats, spearman, top_k, topk_overlap, weighted_in_degree, weighted_out_degree

SEEDS = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]


def analyze(gs: GraphSet, outdir: str | Path = "output", export: bool = True) -> dict:
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    result: dict = {"stats": {}, "pagerank": {}, "communities": {}}
    n = len(gs.logins)
    volume = [gs.graphs["consolidado"].getVertexWeight(v) for v in range(n)]

    for name, g in gs.graphs.items():
        result["stats"][name] = graph_stats(g)

        pr, it = pagerank(g)
        pr_unw, _ = pagerank(g, weighted=False)
        pr_t, _ = pagerank(g, transpose=True)
        win, wout = weighted_in_degree(g), weighted_out_degree(g)
        result["pagerank"][name] = {
            "iteracoes": it,
            "top10_recebe": [(gs.logins[v], round(pr[v], 5)) for v in top_k(pr)],
            "top10_age_transposto": [(gs.logins[v], round(pr_t[v], 5)) for v in top_k(pr_t)],
            "spearman_pr_vs_volume": spearman(pr, volume),
            "spearman_pr_vs_grau_entrada_pond": spearman(pr, win),
            "spearman_pr_vs_sem_peso": spearman(pr, pr_unw),
            "top10_intersecao_com_vs_sem_peso": topk_overlap(pr, pr_unw),
        }

        runs = []
        for s in SEEDS:
            labels, iters = label_propagation(g, seed=s)
            active = {labels[v] for v in range(n) if win[v] + wout[v] > 0}
            runs.append({"seed": s, "Q": modularity(g, labels), "comunidades_ativas": len(active), "iter": iters, "labels": labels})
        best = max(runs, key=lambda r: r["Q"])
        qs = pd.Series([r["Q"] for r in runs])
        sizes = pd.Series(best["labels"]).value_counts()
        result["communities"][name] = {
            "Q_media": float(qs.mean()),
            "Q_desvio": float(qs.std()) if len(qs) > 1 else 0.0,
            "melhor_seed": best["seed"],
            "Q_melhor": best["Q"],
            "comunidades_ativas_melhor": best["comunidades_ativas"],
            "maiores_comunidades": [
                {"id": int(c), "tamanho": int(sz), "membros_top_pr": [gs.logins[v] for v in top_k(pr, n) if best["labels"][v] == c][:5]}
                for c, sz in sizes.head(5).items()
            ],
        }

        if export:
            g.exportToGEPHI(
                str(out / f"{name}.gexf"),
                {"pagerank": pr, "pagerank_transposto": pr_t, "comunidade": best["labels"], "grau_entrada_pond": win, "grau_saida_pond": wout},
            )

    (out / "resultados.json").write_text(json.dumps(result, indent=2, ensure_ascii=False))
    pd.DataFrame(result["stats"]).T.to_csv(out / "estatisticas.csv")
    return result


def print_summary(result: dict) -> None:
    print("\n=== Estatísticas ===")
    print(pd.DataFrame(result["stats"]).T.to_string())
    for name, r in result["pagerank"].items():
        print(f"\n=== PageRank: {name} ({r['iteracoes']} iterações) ===")
        print("  top-10 (quem recebe):", ", ".join(f"{l} ({s})" for l, s in r["top10_recebe"]))
        print("  top-10 transposto (quem age):", ", ".join(l for l, _ in r["top10_age_transposto"]))
        print(f"  Spearman PR × volume: {r['spearman_pr_vs_volume']:.3f}  |  PR × sem peso: {r['spearman_pr_vs_sem_peso']:.3f}"
              f"  |  top-10 em comum com/sem peso: {r['top10_intersecao_com_vs_sem_peso']}")
        c = result["communities"][name]
        print(f"  Comunidades: Q = {c['Q_media']:.3f} ± {c['Q_desvio']:.3f} ({len(SEEDS)} seeds); "
              f"melhor seed {c['melhor_seed']} com {c['comunidades_ativas_melhor']} comunidades ativas")

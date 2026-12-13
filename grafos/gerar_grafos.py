"""Gera os quatro grafos de relações entre usuários e seus artefatos.

Entrada: data/interactions.csv (saída do parser) ou um CSV no mesmo formato.
Para cada grafo (discussoes, issues, revisao, consolidado) cria a pasta
<saida>/<grafo>/ com:
  grafo.gexf        para abrir no Gephi (rótulo = login; atributos: PageRank,
                    PageRank transposto, comunidade, graus ponderados, volume)
  arestas.csv       lista de arestas (origem, destino, peso)
  figura.png        prévia do desenho (só o "núcleo": vértices de maior grau)
  resultados.md     estatísticas, top-10 e comunidades deste grafo
e, em <saida>/, o painel com os 4 grafos e o resumo comparativo.

Tudo é construído com a biblioteca própria (grafolib) e os algoritmos do grupo
(PageRank e propagação de rótulos). matplotlib é usado só para desenhar.

Uso:
  python -m grafos.gerar_grafos                                   # dados reais
  python -m grafos.gerar_grafos --exemplo                         # dados SINTÉTICOS
  python -m grafos.gerar_grafos --csv outro.csv --saida pasta --nucleo 150
"""

from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from algorithms.communities import label_propagation, modularity  # noqa: E402
from algorithms.pagerank import pagerank  # noqa: E402
from algorithms.stats import graph_stats, spearman, top_k, topk_overlap, weighted_in_degree, weighted_out_degree  # noqa: E402
from builder.build_graphs import GRAPH_TYPES, GraphSet, build_from_csv  # noqa: E402
from grafolib import AbstractGraph  # noqa: E402

from .layout import fruchterman_reingold  # noqa: E402

TITULOS = {
    "discussoes": "Discussões (comentários, peso 2)",
    "issues": "Gerenciamento de issues (fechamento, peso 3)",
    "revisao": "Revisão e integração (review 4, merge 5)",
    "consolidado": "Consolidado (soma de todas as interações)",
}
SEEDS = range(10)
CORES = ["#2a78b5", "#e8743b", "#19a979", "#ed4a7b", "#945ecf", "#13a4b4", "#525df4", "#bf399e", "#6c8893", "#ee6868"]


def analisar(g: AbstractGraph, gs: GraphSet) -> dict:
    n = g.getVertexCount()
    pr, it = pagerank(g)
    pr_t, _ = pagerank(g, transpose=True)
    pr_sp, _ = pagerank(g, weighted=False)
    win, wout = weighted_in_degree(g), weighted_out_degree(g)
    volume = [g.getVertexWeight(v) for v in range(n)]
    runs = [(modularity(g, lab), s, lab) for s in SEEDS for lab in [label_propagation(g, seed=s)[0]]]
    q_vals = [q for q, _, _ in runs]
    q_best, seed_best, com = max(runs, key=lambda r: r[0])
    ativos = [v for v in range(n) if win[v] + wout[v] > 0]
    return {
        "stats": graph_stats(g), "pr": pr, "pr_t": pr_t, "pr_sp": pr_sp, "iter": it,
        "win": win, "wout": wout, "volume": volume, "com": com, "ativos": ativos,
        "q_media": sum(q_vals) / len(q_vals),
        "q_desvio": math.sqrt(sum((q - sum(q_vals) / len(q_vals)) ** 2 for q in q_vals) / max(len(q_vals) - 1, 1)),
        "q_best": q_best, "seed_best": seed_best,
    }


def nucleo(a: dict, k: int) -> list[int]:
    """Os k vértices ativos de maior grau ponderado total (entrada + saída)."""
    tot = [a["win"][v] + a["wout"][v] for v in range(len(a["win"]))]
    return sorted(a["ativos"], key=lambda v: (-tot[v], v))[:k]


def cor_comunidade(a: dict, verts: list[int]) -> dict[int, str]:
    """As 9 maiores comunidades (entre os vértices desenhados) ganham cor; o resto, cinza."""
    cont: dict[int, int] = {}
    for v in verts:
        cont[a["com"][v]] = cont.get(a["com"][v], 0) + 1
    ordem = sorted(cont, key=lambda c: -cont[c])
    cor = {c: CORES[i] if i < 9 else "#b0b0b0" for i, c in enumerate(ordem)}
    return {v: cor[a["com"][v]] for v in verts}


def desenhar(ax, g: AbstractGraph, a: dict, gs: GraphSet, k: int, titulo: str, rotulos: int = 8) -> int:
    verts = nucleo(a, k)
    if not verts:
        ax.set_title(titulo + "\n(sem arestas)", fontsize=10)
        ax.axis("off")
        return 0
    loc = {v: i for i, v in enumerate(verts)}
    edges = [(loc[u], loc[v], w) for u, v, w in g.getEdges() if u in loc and v in loc]
    pos = fruchterman_reingold(len(verts), edges, seed=1)
    wmax = max((w for _, _, w in edges), default=1)
    for u, v, w in edges:
        ax.annotate("", xy=pos[v], xytext=pos[u],
                    arrowprops=dict(arrowstyle="-|>", lw=0.3 + 2.2 * math.log1p(w) / math.log1p(wmax),
                                    color="#7a7a7a", alpha=0.35, shrinkA=3, shrinkB=5, mutation_scale=6))
    prs = [a["pr"][v] for v in verts]
    pmax = max(prs) or 1
    cores = cor_comunidade(a, verts)
    ax.scatter(pos[:, 0], pos[:, 1], s=[15 + 600 * p / pmax for p in prs], c=[cores[v] for v in verts],
               edgecolors="white", linewidths=0.6, zorder=3)
    for v in sorted(verts, key=lambda x: -a["pr"][x])[:rotulos]:
        x, y = pos[loc[v]]
        ax.text(x, y + 0.045, gs.logins[v], fontsize=6.5, ha="center", zorder=4,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.75))
    ax.set_title(titulo, fontsize=10)
    ax.axis("off")
    return len(verts)


def salvar_arestas(g: AbstractGraph, gs: GraphSet, path: Path) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["origem", "destino", "peso"])
        for u, v, p in sorted(g.getEdges(), key=lambda e: (-e[2], e[0], e[1])):
            w.writerow([gs.logins[u], gs.logins[v], p])


def tabela_top(gs: GraphSet, scores: list[float], k: int = 10, fmt: str = "{:.5f}") -> str:
    linhas = ["| # | login | valor |", "|---|---|---|"]
    for i, v in enumerate(top_k(scores, k), 1):
        if scores[v] > 0:
            linhas.append(f"| {i} | `{gs.logins[v]}` | {fmt.format(scores[v])} |")
    return "\n".join(linhas)


def escrever_resultados(nome: str, g: AbstractGraph, a: dict, gs: GraphSet, k_desenho: int, aviso: str, path: Path) -> None:
    s = a["stats"]
    n = len(gs.logins)
    tam: dict[int, int] = {}
    for v in a["ativos"]:
        tam[a["com"][v]] = tam.get(a["com"][v], 0) + 1
    maiores = sorted(tam.items(), key=lambda x: -x[1])[:5]
    ativos = set(a["ativos"])
    ordem_pr = top_k(a["pr"], n)
    com_txt = "\n".join(
        f"| {c} | {t} | " + ", ".join([f"`{gs.logins[v]}`" for v in ordem_pr if a["com"][v] == c and v in ativos][:5]) + " |"
        for c, t in maiores
    )
    md = f"""# Resultados: {TITULOS[nome]}

{aviso}
Gerado automaticamente por `python -m grafos.gerar_grafos`. A explicação conceitual deste
grafo está em [`../../{nome}.md`](../../{nome}.md) (ou em `grafos/{nome}.md`).

## Estatísticas

| Medida | Valor |
|---|---|
| Vértices (mapa global, todos os grafos) | {s['V']} |
| Vértices ativos (com pelo menos uma aresta aqui) | {s['V_ativos']} |
| Arestas | {s['E']} |
| Densidade E / (n(n-1)) | {s['densidade']:.6f} |
| Componentes fracamente conexos (inclui isolados) | {s['componentes_fracos']} |
| Maior componente fraco | {s['maior_componente']} |
| Grau de entrada máximo | {s['grau_entrada_max']} |
| Grau de saída máximo | {s['grau_saida_max']} |
| Peso total das arestas | {s['peso_total']:.0f} |

## Quem mais RECEBE interações (PageRank no grafo original, {a['iter']} iterações)

{tabela_top(gs, a['pr'])}

## Quem mais AGE (PageRank no grafo transposto)

{tabela_top(gs, a['pr_t'])}

## Grau ponderado

Entrada (soma dos pesos recebidos):

{tabela_top(gs, a['win'], fmt='{:.0f}')}

Saída (soma dos pesos emitidos):

{tabela_top(gs, a['wout'], fmt='{:.0f}')}

## Volume × importância e efeito do peso

| Comparação | Valor |
|---|---|
| Spearman PageRank × volume (itens abertos) | {spearman(a['pr'], a['volume']):.3f} |
| Spearman PageRank × grau de entrada ponderado | {spearman(a['pr'], a['win']):.3f} |
| Spearman PageRank com peso × sem peso | {spearman(a['pr'], a['pr_sp']):.3f} |
| Top-10 em comum, com peso × sem peso | {topk_overlap(a['pr'], a['pr_sp'])} de 10 |

## Comunidades (propagação de rótulos, {len(SEEDS)} seeds)

Modularidade Q = {a['q_media']:.3f} ± {a['q_desvio']:.3f}; melhor seed = {a['seed_best']} (Q = {a['q_best']:.3f}),
com {len(tam)} comunidades entre os vértices ativos.

| Comunidade | Tamanho | Membros de maior PageRank |
|---|---|---|
{com_txt}

## Figura

![{nome}](figura.png)

A figura mostra só o núcleo: os {k_desenho} vértices ativos de maior grau ponderado total.
Tamanho = PageRank, cor = comunidade (cinza = comunidades fora das 9 maiores),
espessura da seta = peso (escala log). O grafo completo está em `grafo.gexf`.
"""
    path.write_text(md, encoding="utf-8")


def escrever_resumo(gs: GraphSet, res: dict[str, dict], aviso: str, csv_path: Path, path: Path) -> None:
    nomes = list(GRAPH_TYPES)
    linhas = ["| Grafo | V ativos | E | Densidade | Comp. fracos* | Maior comp. | Grau ent. máx | Grau saí. máx | Peso total | Q (média) |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    for nm in nomes:
        s, a = res[nm]["stats"], res[nm]
        linhas.append(f"| {nm} | {s['V_ativos']} | {s['E']} | {s['densidade']:.5f} | {s['componentes_fracos']} | "
                      f"{s['maior_componente']} | {s['grau_entrada_max']} | {s['grau_saida_max']} | {s['peso_total']:.0f} | {a['q_media']:.3f} |")
    comp = ["| | " + " | ".join(nomes) + " |", "|---|" + "---|" * len(nomes)]
    for a1 in nomes:
        comp.append(f"| **{a1}** | " + " | ".join(
            f"{spearman(res[a1]['pr'], res[a2]['pr']):.2f} / {topk_overlap(res[a1]['pr'], res[a2]['pr'])}" for a2 in nomes) + " |")
    top = ["| # | " + " | ".join(nomes) + " |", "|---|" + "---|" * len(nomes)]
    tops = {nm: top_k(res[nm]["pr"], 10) for nm in nomes}
    for i in range(10):
        top.append(f"| {i + 1} | " + " | ".join(f"`{gs.logins[tops[nm][i]]}`" if i < len(tops[nm]) else "" for nm in nomes) + " |")
    md = f"""# Resumo comparativo dos quatro grafos

{aviso}
Fonte: `{csv_path}`. Usuários no mapa global: {len(gs.logins)}.

## Estatísticas

{chr(10).join(linhas)}

\\* Conta os vértices isolados como componentes (o mapa de índices é o mesmo nos quatro grafos).

## Top-10 por PageRank (quem recebe interações relevantes)

{chr(10).join(top)}

## Os grafos concordam? (PageRank: Spearman / nº do top-10 em comum)

{chr(10).join(comp)}

## Painel

![painel](painel.png)

Detalhes de cada grafo: [discussoes](discussoes/resultados.md), [issues](issues/resultados.md),
[revisao](revisao/resultados.md), [consolidado](consolidado/resultados.md).
"""
    path.write_text(md, encoding="utf-8")


def gerar(csv_path: Path, saida: Path, k: int, aviso: str) -> dict[str, dict]:
    gs = build_from_csv(csv_path)
    saida.mkdir(parents=True, exist_ok=True)
    res: dict[str, dict] = {}
    fig_p, axs = plt.subplots(2, 2, figsize=(14, 13))
    for ax_p, (nome, g) in zip(axs.flat, gs.graphs.items()):
        print(f"[{nome}] {g!r}")
        a = analisar(g, gs)
        res[nome] = a
        d = saida / nome
        d.mkdir(exist_ok=True)
        g.exportToGEPHI(str(d / "grafo.gexf"), {
            "pagerank": a["pr"], "pagerank_transposto": a["pr_t"], "comunidade": a["com"],
            "grau_entrada_pond": a["win"], "grau_saida_pond": a["wout"],
        })
        salvar_arestas(g, gs, d / "arestas.csv")
        fig, ax = plt.subplots(figsize=(10, 10))
        kk = desenhar(ax, g, a, gs, k, TITULOS[nome] + ("\n[DADOS SINTÉTICOS]" if aviso else ""), rotulos=12)
        fig.tight_layout()
        fig.savefig(d / "figura.png", dpi=150)
        plt.close(fig)
        desenhar(ax_p, g, a, gs, k, TITULOS[nome], rotulos=6)
        escrever_resultados(nome, g, a, gs, kk, aviso, d / "resultados.md")
    if aviso:
        fig_p.suptitle("DADOS SINTÉTICOS (fictícios), apenas ilustração", fontsize=13, color="#b00020")
    fig_p.tight_layout()
    fig_p.savefig(saida / "painel.png", dpi=130)
    plt.close(fig_p)
    escrever_resumo(gs, res, aviso, csv_path, saida / "resumo.md")
    (saida / "estatisticas.json").write_text(
        json.dumps({nm: res[nm]["stats"] for nm in res}, indent=2, ensure_ascii=False), encoding="utf-8")
    return res


AVISO_SINTETICO = ("> **ATENÇÃO: DADOS SINTÉTICOS (FICTÍCIOS).** Gerados por `grafos/exemplo_sintetico.py` só para "
                   "ilustrar o formato dos grafos. Não vêm do scikit-learn e **não podem ir para o relatório**.\n")


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--csv", default="data/interactions.csv")
    ap.add_argument("--saida", default="grafos/scikit-learn")
    ap.add_argument("--nucleo", type=int, default=120, help="nº de vértices desenhados no PNG")
    ap.add_argument("--exemplo", action="store_true", help="usa dados SINTÉTICOS em grafos/exemplo_sintetico/")
    args = ap.parse_args(argv)
    if args.exemplo:
        from .exemplo_sintetico import gerar as gerar_sint
        from parser.parse_raw import write_csv

        base = Path("grafos/exemplo_sintetico")
        csv_path = base / "interactions_sintetico.csv"
        write_csv(gerar_sint(), csv_path)
        gerar(csv_path, base, args.nucleo, AVISO_SINTETICO)
        print(f"Exemplo sintético gerado em {base}/")
    else:
        csv_path = Path(args.csv)
        if not csv_path.exists():
            raise SystemExit(f"{csv_path} não existe. Rode o coletor e o parser antes (ver grafos/README.md), "
                             "ou use --exemplo para ver os grafos com dados sintéticos.")
        gerar(csv_path, Path(args.saida), args.nucleo, "")
        print(f"Grafos gerados em {args.saida}/")


if __name__ == "__main__":
    main()

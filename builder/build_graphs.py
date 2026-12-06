"""Builder: interactions.csv -> grafos da biblioteca própria.

- Um único mapa global login -> índice, construído com a união de todos os
  usuários (inclusive quem só abriu itens), usado pelos quatro grafos. Assim
  os índices são comparáveis entre grafos e o consolidado é a soma direta.
- Índices atribuídos em ordem alfabética de login (determinístico).
- Peso do vértice = nº de issues/PRs abertos no período (volume de atividade).
- Peso da aresta acumula por frequência: addEdge + setEdgeWeight(w) na primeira
  ocorrência, setEdgeWeight(get + w) nas seguintes.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path

from grafolib import AbstractGraph, AdjacencyListGraph

GRAPH_TYPES = {
    "discussoes": {"comment"},
    "issues": {"close"},
    "revisao": {"review", "merge"},
    "consolidado": {"comment", "close", "review", "merge"},
}


@dataclass
class GraphSet:
    logins: list[str]
    index: dict[str, int]
    graphs: dict[str, AbstractGraph]


def read_interactions(path: str | Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def add_weighted(g: AbstractGraph, u: int, v: int, w: float) -> None:
    if g.hasEdge(u, v):
        g.setEdgeWeight(u, v, g.getEdgeWeight(u, v) + w)
    else:
        g.addEdge(u, v)
        g.setEdgeWeight(u, v, w)


def build(rows: list[dict], graph_cls: type[AbstractGraph] = AdjacencyListGraph) -> GraphSet:
    users = set()
    for r in rows:
        users.add(r["source_login"])
        if r["target_login"]:
            users.add(r["target_login"])
    logins = sorted(users)
    index = {login: i for i, login in enumerate(logins)}
    n = len(logins)

    graphs = {name: graph_cls(n) for name in GRAPH_TYPES}
    opened = [0.0] * n
    for r in rows:
        u = index[r["source_login"]]
        if r["type"] == "open":
            opened[u] += float(r["weight"])
            continue
        v = index[r["target_login"]]
        for name, kinds in GRAPH_TYPES.items():
            if r["type"] in kinds:
                add_weighted(graphs[name], u, v, float(r["weight"]))

    for g in graphs.values():
        for i, login in enumerate(logins):
            g.setVertexLabel(i, login)
            g.setVertexWeight(i, opened[i])
    return GraphSet(logins, index, graphs)


def build_from_csv(path: str | Path, graph_cls: type[AbstractGraph] = AdjacencyListGraph) -> GraphSet:
    return build(read_interactions(path), graph_cls)

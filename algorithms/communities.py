"""Propagação de rótulos (Raghavan, Albert e Kumara, 2007) e modularidade
(Newman e Girvan, 2004), implementadas à mão.

Decisões:
- O grafo é tratado como NÃO direcionado: o peso entre i e j é
  A_ij = w(i,j) + w(j,i). Comunidade é uma noção de "quem interage com quem",
  independente de quem iniciou.
- Atualização assíncrona em ordem aleatória; empates resolvidos aleatoriamente.
- Parada (critério de Raghavan): todo vértice já tem um rótulo que é máximo
  entre os vizinhos. Seed fixa para reprodutibilidade; rodar várias seeds.

Modularidade ponderada, com W = soma de todos os pesos (cada aresta direcionada
contada uma vez) e k_i = grau ponderado não direcionado:
    Q = Σ_c [ W_in(c)/W - (D_c / 2W)² ]
"""

from __future__ import annotations

import random
from collections import defaultdict

from grafolib import AbstractGraph


def undirected_adjacency(g: AbstractGraph, weighted: bool = True) -> list[dict[int, float]]:
    adj: list[dict[int, float]] = [defaultdict(float) for _ in range(g.getVertexCount())]
    for u, v, w in g.getEdges():
        w = w if weighted else 1.0
        adj[u][v] += w
        adj[v][u] += w
    return adj


def label_propagation(
    g: AbstractGraph, seed: int = 42, max_iter: int = 100, weighted: bool = True
) -> tuple[list[int], int]:
    """Retorna (rótulo de cada vértice, nº de iterações). Rótulos renumerados 0..k-1
    em ordem decrescente de tamanho da comunidade."""
    rng = random.Random(seed)
    n = g.getVertexCount()
    adj = undirected_adjacency(g, weighted)
    labels = list(range(n))
    order = list(range(n))

    def best_labels(v: int) -> list[int]:
        score: dict[int, float] = defaultdict(float)
        for u, w in adj[v].items():
            score[labels[u]] += w
        if not score:
            return [labels[v]]
        top = max(score.values())
        return [lab for lab, s in score.items() if s == top]

    it = 0
    for it in range(1, max_iter + 1):
        rng.shuffle(order)
        for v in order:
            cands = best_labels(v)
            if labels[v] not in cands:
                labels[v] = rng.choice(sorted(cands))
        if all(labels[v] in best_labels(v) for v in range(n)):
            break
    return _relabel_by_size(labels), it


def _relabel_by_size(labels: list[int]) -> list[int]:
    size: dict[int, int] = defaultdict(int)
    for lab in labels:
        size[lab] += 1
    ranking = sorted(size, key=lambda lab: (-size[lab], lab))
    new_id = {lab: i for i, lab in enumerate(ranking)}
    return [new_id[lab] for lab in labels]


def modularity(g: AbstractGraph, labels: list[int], weighted: bool = True) -> float:
    total = 0.0
    w_in: dict[int, float] = defaultdict(float)
    deg_c: dict[int, float] = defaultdict(float)
    for u, v, w in g.getEdges():
        w = w if weighted else 1.0
        total += w
        deg_c[labels[u]] += w
        deg_c[labels[v]] += w
        if labels[u] == labels[v]:
            w_in[labels[u]] += w
    if total == 0:
        return 0.0
    return sum(w_in[c] / total - (deg_c[c] / (2 * total)) ** 2 for c in deg_c)

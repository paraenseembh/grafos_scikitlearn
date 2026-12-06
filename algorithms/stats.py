"""Estatísticas descritivas e comparação de rankings (todas implementadas à mão,
exceto a correlação de Spearman, calculada com pandas, que é permitido)."""

from __future__ import annotations

from collections import deque

import pandas as pd

from grafolib import AbstractGraph


def weak_components(g: AbstractGraph) -> list[int]:
    """Rótulo de componente fracamente conexo de cada vértice (BFS não direcionada)."""
    n = g.getVertexCount()
    comp = [-1] * n
    c = 0
    for s in range(n):
        if comp[s] != -1:
            continue
        comp[s] = c
        q = deque([s])
        while q:
            u = q.popleft()
            for w in list(g.getSuccessors(u)) + list(g.getPredecessors(u)):
                if comp[w] == -1:
                    comp[w] = c
                    q.append(w)
        c += 1
    return comp


def graph_stats(g: AbstractGraph) -> dict:
    n, m = g.getVertexCount(), g.getEdgeCount()
    comp = weak_components(g)
    sizes = pd.Series(comp).value_counts() if n else pd.Series(dtype=int)
    active = [v for v in range(n) if g.getVertexInDegree(v) + g.getVertexOutDegree(v) > 0]
    return {
        "V": n,
        "V_ativos": len(active),
        "E": m,
        "densidade": m / (n * (n - 1)) if n > 1 else 0.0,
        "componentes_fracos": len(sizes),
        "maior_componente": int(sizes.max()) if n else 0,
        "grau_entrada_max": max((g.getVertexInDegree(v) for v in range(n)), default=0),
        "grau_saida_max": max((g.getVertexOutDegree(v) for v in range(n)), default=0),
        "peso_total": sum(w for _, _, w in g.getEdges()),
    }


def weighted_in_degree(g: AbstractGraph) -> list[float]:
    out = [0.0] * g.getVertexCount()
    for _, v, w in g.getEdges():
        out[v] += w
    return out


def weighted_out_degree(g: AbstractGraph) -> list[float]:
    out = [0.0] * g.getVertexCount()
    for u, _, w in g.getEdges():
        out[u] += w
    return out


def top_k(scores: list[float], k: int = 10) -> list[int]:
    return sorted(range(len(scores)), key=lambda v: (-scores[v], v))[:k]


def spearman(a: list[float], b: list[float]) -> float:
    """Spearman = correlação de Pearson entre os POSTOS (empates recebem o posto médio)."""
    if len(a) < 2:
        return float("nan")
    return float(pd.Series(a).rank().corr(pd.Series(b).rank()))


def topk_overlap(a: list[float], b: list[float], k: int = 10) -> int:
    return len(set(top_k(a, k)) & set(top_k(b, k)))

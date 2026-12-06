"""PageRank ponderado (Page et al., 1999; Brin e Page, 1998), implementado à mão.

PR(v) = (1-d)/N + d * [ Σ_{u->v} PR(u) * w(u,v) / W_out(u)  +  D/N ]

- d = 0,85 (fator de amortecimento).
- W_out(u) = soma dos pesos das arestas que saem de u.
- D = massa dos vértices sem saída (dangling), redistribuída uniformemente.
- Parada: ||PR_t - PR_{t-1}||_1 < tol.

Interpretação na Etapa 2: a aresta vai de quem AGE para quem RECEBE, então o
PageRank destaca quem recebe interações relevantes (autores cujos PRs atraem
reviews e merges). Para ranquear quem revisa, use transpose=True.

Complexidade: O(k · (n + m)), k = nº de iterações.
"""

from __future__ import annotations

from grafolib import AbstractGraph


def pagerank(
    g: AbstractGraph,
    d: float = 0.85,
    tol: float = 1e-6,
    max_iter: int = 200,
    weighted: bool = True,
    transpose: bool = False,
) -> tuple[list[float], int]:
    """Retorna (vetor de PageRank, nº de iterações)."""
    n = g.getVertexCount()
    if n == 0:
        return [], 0

    # Pré-computa, para cada v, a lista de (u, w(u,v)) que chegam em v,
    # e W_out(u). Com transpose=True, inverte o sentido das arestas.
    incoming: list[list[tuple[int, float]]] = [[] for _ in range(n)]
    wout = [0.0] * n
    for u, v, w in g.getEdges():
        w = w if weighted else 1.0
        if transpose:
            u, v = v, u
        incoming[v].append((u, w))
        wout[u] += w

    pr = [1.0 / n] * n
    for it in range(1, max_iter + 1):
        dangling = sum(pr[u] for u in range(n) if wout[u] == 0)
        base = (1 - d) / n + d * dangling / n
        new = [base + d * sum(pr[u] * w / wout[u] for u, w in incoming[v]) for v in range(n)]
        diff = sum(abs(a - b) for a, b in zip(new, pr))
        pr = new
        if diff < tol:
            return pr, it
    return pr, max_iter

"""Representação por matriz de adjacência.

adj[u][v] guarda o peso da aresta, ou None se ela não existe.
Decisão: None (e não 0) indica ausência, porque peso 0 é um peso válido.
Graus de entrada/saída são mantidos em vetores atualizados em add/remove,
para que getVertexIn/OutDegree sejam O(1).

Complexidades: hasEdge/add/remove/peso O(1); sucessores/predecessores O(n);
memória O(n²).
"""

from __future__ import annotations

from .abstract_graph import AbstractGraph
from .exceptions import EdgeNotFoundError, SelfLoopError


class AdjacencyMatrixGraph(AbstractGraph):
    def __init__(self, numVertices: int):
        super().__init__(numVertices)
        self._adj: list[list[float | None]] = [[None] * numVertices for _ in range(numVertices)]
        self._edgeCount = 0
        self._inDeg = [0] * numVertices
        self._outDeg = [0] * numVertices

    def getEdgeCount(self) -> int:
        return self._edgeCount

    def hasEdge(self, u: int, v: int) -> bool:
        self._validate_vertex(u)
        self._validate_vertex(v)
        return self._adj[u][v] is not None

    def addEdge(self, u: int, v: int) -> None:
        self._validate_vertex(u)
        self._validate_vertex(v)
        if u == v:
            raise SelfLoopError(f"laço não permitido: ({u}, {u})")
        if self._adj[u][v] is not None:
            return  # idempotente
        self._adj[u][v] = 1.0
        self._edgeCount += 1
        self._outDeg[u] += 1
        self._inDeg[v] += 1

    def removeEdge(self, u: int, v: int) -> None:
        self._require_edge(u, v)
        self._adj[u][v] = None
        self._edgeCount -= 1
        self._outDeg[u] -= 1
        self._inDeg[v] -= 1

    def getVertexInDegree(self, u: int) -> int:
        self._validate_vertex(u)
        return self._inDeg[u]

    def getVertexOutDegree(self, u: int) -> int:
        self._validate_vertex(u)
        return self._outDeg[u]

    def setEdgeWeight(self, u: int, v: int, w: float) -> None:
        self._require_edge(u, v)
        self._adj[u][v] = self._validate_weight(w)

    def getEdgeWeight(self, u: int, v: int) -> float:
        self._require_edge(u, v)
        w = self._adj[u][v]
        if w is None:  # pragma: no cover - protegido por _require_edge
            raise EdgeNotFoundError((u, v))
        return w

    def getSuccessors(self, u: int) -> list[int]:
        self._validate_vertex(u)
        row = self._adj[u]
        return [v for v in range(self._n) if row[v] is not None]

    def getPredecessors(self, u: int) -> list[int]:
        self._validate_vertex(u)
        return [v for v in range(self._n) if self._adj[v][u] is not None]

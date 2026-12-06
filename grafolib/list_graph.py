"""Representação por listas de adjacência.

succ[u] = {v: peso} e pred[v] = {u: peso}. Guardar as duas direções custa o
dobro de memória, mas deixa predecessores e grau de entrada em O(1)/O(grau),
o que é essencial para PageRank e para a BFS não direcionada do isConnected.

Complexidades: hasEdge/add/remove/peso O(1) esperado (dict); graus O(1);
sucessores O(grau⁺), predecessores O(grau⁻); memória O(n + m).
"""

from __future__ import annotations

from .abstract_graph import AbstractGraph
from .exceptions import SelfLoopError


class AdjacencyListGraph(AbstractGraph):
    def __init__(self, numVertices: int):
        super().__init__(numVertices)
        self._succ: list[dict[int, float]] = [dict() for _ in range(numVertices)]
        self._pred: list[dict[int, float]] = [dict() for _ in range(numVertices)]
        self._edgeCount = 0

    def getEdgeCount(self) -> int:
        return self._edgeCount

    def hasEdge(self, u: int, v: int) -> bool:
        self._validate_vertex(u)
        self._validate_vertex(v)
        return v in self._succ[u]

    def addEdge(self, u: int, v: int) -> None:
        self._validate_vertex(u)
        self._validate_vertex(v)
        if u == v:
            raise SelfLoopError(f"laço não permitido: ({u}, {u})")
        if v in self._succ[u]:
            return  # idempotente
        self._succ[u][v] = 1.0
        self._pred[v][u] = 1.0
        self._edgeCount += 1

    def removeEdge(self, u: int, v: int) -> None:
        self._require_edge(u, v)
        del self._succ[u][v]
        del self._pred[v][u]
        self._edgeCount -= 1

    def getVertexInDegree(self, u: int) -> int:
        self._validate_vertex(u)
        return len(self._pred[u])

    def getVertexOutDegree(self, u: int) -> int:
        self._validate_vertex(u)
        return len(self._succ[u])

    def setEdgeWeight(self, u: int, v: int, w: float) -> None:
        self._require_edge(u, v)
        w = self._validate_weight(w)
        self._succ[u][v] = w
        self._pred[v][u] = w

    def getEdgeWeight(self, u: int, v: int) -> float:
        self._require_edge(u, v)
        return self._succ[u][v]

    def getSuccessors(self, u: int) -> list[int]:
        self._validate_vertex(u)
        return list(self._succ[u])

    def getPredecessors(self, u: int) -> list[int]:
        self._validate_vertex(u)
        return list(self._pred[u])

    def getEdges(self) -> list[tuple[int, int, float]]:
        return [(u, v, w) for u in range(self._n) for v, w in self._succ[u].items()]

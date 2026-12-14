"""Classe abstrata com todo o comportamento que NÃO depende da representação.

Decisões de projeto (documentadas também no README):
- Vértices são inteiros 0..n-1, fixos na construção.
- Peso inicial de vértice = 0.0; peso inicial de aresta = 1.0.
- addEdge repetido é idempotente (não altera contador nem peso).
- addEdge(u, u) lança SelfLoopError (grafo simples).
- removeEdge de aresta inexistente lança EdgeNotFoundError.
- isDivergent/isConvergent com alguma aresta inexistente lançam EdgeNotFoundError;
  a mesma aresta passada duas vezes retorna False (não são duas arestas distintas).
- isConnected usa conectividade FRACA (ignora direção). n = 0 -> True (vacuamente),
  n = 1 -> True.
- isCompleteGraph: edgeCount == n(n-1). Vale porque o grafo é simples.
"""

from __future__ import annotations

import math
from abc import ABC, abstractmethod
from collections import deque
from typing import Iterable

from .exceptions import (
    EdgeNotFoundError,
    InvalidVertexError,
    InvalidWeightError,
)


class AbstractGraph(ABC):
    def __init__(self, numVertices: int):
        if not isinstance(numVertices, int) or numVertices < 0:
            raise ValueError("numVertices deve ser um inteiro >= 0")
        self._n = numVertices
        self._vertexWeights = [0.0] * numVertices
        self._labels = [str(i) for i in range(numVertices)]

    # ------------------------------------------------------------------ util
    def _validate_vertex(self, v: int) -> None:
        if not isinstance(v, int) or isinstance(v, bool) or v < 0 or v >= self._n:
            raise InvalidVertexError(f"vértice inválido: {v!r} (n = {self._n})")

    @staticmethod
    def _validate_weight(w: float) -> float:
        if isinstance(w, bool) or not isinstance(w, (int, float)):
            raise InvalidWeightError(f"peso não numérico: {w!r}")
        if math.isnan(w) or math.isinf(w):
            raise InvalidWeightError(f"peso inválido: {w!r}")
        return float(w)

    def _require_edge(self, u: int, v: int) -> None:
        if not self.hasEdge(u, v):
            raise EdgeNotFoundError(f"aresta inexistente: ({u}, {v})")

    # ------------------------------------------------------------- vértices
    def getVertexCount(self) -> int:
        return self._n

    def setVertexWeight(self, v: int, w: float) -> None:
        self._validate_vertex(v)
        self._vertexWeights[v] = self._validate_weight(w)

    def getVertexWeight(self, v: int) -> float:
        self._validate_vertex(v)
        return self._vertexWeights[v]

    # Extensão da API: rótulo (login do GitHub na Etapa 2).
    def setVertexLabel(self, v: int, label: str) -> None:
        self._validate_vertex(v)
        self._labels[v] = str(label)

    def getVertexLabel(self, v: int) -> str:
        self._validate_vertex(v)
        return self._labels[v]

    # ------------------------------------------------- abstratos (representação)
    @abstractmethod
    def getEdgeCount(self) -> int: ...

    @abstractmethod
    def hasEdge(self, u: int, v: int) -> bool: ...

    @abstractmethod
    def addEdge(self, u: int, v: int) -> None: ...

    @abstractmethod
    def removeEdge(self, u: int, v: int) -> None: ...

    @abstractmethod
    def getVertexInDegree(self, u: int) -> int: ...

    @abstractmethod
    def getVertexOutDegree(self, u: int) -> int: ...

    @abstractmethod
    def setEdgeWeight(self, u: int, v: int, w: float) -> None: ...

    @abstractmethod
    def getEdgeWeight(self, u: int, v: int) -> float: ...

    @abstractmethod
    def getSuccessors(self, u: int) -> list[int]:
        """Extensão da API: lista de v tais que (u, v) existe."""

    @abstractmethod
    def getPredecessors(self, u: int) -> list[int]:
        """Extensão da API: lista de v tais que (v, u) existe."""

    # ------------------------------------------- relações (via hasEdge)
    def isSuccessor(self, u: int, v: int) -> bool:
        """v é sucessor de u  <=>  existe a aresta (u, v)."""
        self._validate_vertex(u)
        self._validate_vertex(v)
        return self.hasEdge(u, v)

    def isPredecessor(self, u: int, v: int) -> bool:
        """u é predecessor de v  <=>  existe a aresta (u, v).

        Seção 2.4 do enunciado: isSuccessor(u,v) e isPredecessor(u,v) retornam
        verdadeiro quando existe a aresta de u para v. As duas consultas
        respondem à mesma pergunta, cada uma do ponto de vista de um extremo."""
        self._validate_vertex(u)
        self._validate_vertex(v)
        return self.hasEdge(u, v)

    def isDivergent(self, u1: int, v1: int, u2: int, v2: int) -> bool:
        """(u1,v1) e (u2,v2) são divergentes se saem do mesmo vértice."""
        self._require_edge(u1, v1)
        self._require_edge(u2, v2)
        if (u1, v1) == (u2, v2):
            return False
        return u1 == u2

    def isConvergent(self, u1: int, v1: int, u2: int, v2: int) -> bool:
        """(u1,v1) e (u2,v2) são convergentes se chegam ao mesmo vértice."""
        self._require_edge(u1, v1)
        self._require_edge(u2, v2)
        if (u1, v1) == (u2, v2):
            return False
        return v1 == v2

    def isIncident(self, u: int, v: int, x: int) -> bool:
        """O vértice x é incidente à aresta (u, v)?"""
        self._validate_vertex(x)
        self._require_edge(u, v)
        return x == u or x == v

    def getEdges(self) -> list[tuple[int, int, float]]:
        """Extensão da API: todas as arestas (u, v, peso)."""
        return [
            (u, v, self.getEdgeWeight(u, v))
            for u in range(self._n)
            for v in self.getSuccessors(u)
        ]

    # ------------------------------------------- propriedades do grafo
    def isEmptyGraph(self) -> bool:
        return self.getEdgeCount() == 0

    def isCompleteGraph(self) -> bool:
        return self.getEdgeCount() == self._n * (self._n - 1)

    def isConnected(self) -> bool:
        """Conectividade fraca: BFS ignorando o sentido das arestas."""
        if self._n <= 1:
            return True
        visited = [False] * self._n
        visited[0] = True
        queue = deque([0])
        seen = 1
        while queue:
            u = queue.popleft()
            for w in self._undirected_neighbors(u):
                if not visited[w]:
                    visited[w] = True
                    seen += 1
                    queue.append(w)
        return seen == self._n

    def _undirected_neighbors(self, u: int) -> Iterable[int]:
        yield from self.getSuccessors(u)
        yield from self.getPredecessors(u)

    # ------------------------------------------------------------- Gephi
    def exportToGEPHI(self, path: str, vertex_attrs: dict[str, list] | None = None) -> None:
        from .gephi import write_gexf

        write_gexf(self, path, vertex_attrs or {})

    def __repr__(self) -> str:
        return f"{type(self).__name__}(V={self._n}, E={self.getEdgeCount()})"

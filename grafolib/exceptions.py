"""Exceções da biblioteca de grafos.

Decisão: todas herdam de GraphError, para que o chamador possa capturar
qualquer erro da biblioteca com um único `except GraphError`.
"""


class GraphError(Exception):
    """Erro base da biblioteca."""


class InvalidVertexError(GraphError, IndexError):
    """Índice de vértice fora do intervalo [0, n)."""


class SelfLoopError(GraphError, ValueError):
    """Tentativa de criar um laço (u, u): o grafo deve ser simples."""


class EdgeNotFoundError(GraphError, KeyError):
    """Operação sobre uma aresta que não existe."""


class InvalidWeightError(GraphError, ValueError):
    """Peso não numérico, NaN ou infinito."""

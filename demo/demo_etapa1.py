"""Demonstração da Etapa 1: passa por todas as operações da API nas duas
representações, imprimindo entrada e saída. Serve de roteiro para a apresentação.

Uso:  python -m demo.demo_etapa1
"""

from __future__ import annotations

import os

from grafolib import AdjacencyListGraph, AdjacencyMatrixGraph, GraphError


def fmt(args):
    return ", ".join(repr(a) for a in args)


def call(g, op, *args):
    try:
        out = getattr(g, op)(*args)
        print(f"  {op}({fmt(args)}) -> {out}")
        return out
    except GraphError as e:
        print(f"  {op}({fmt(args)}) -> ERRO {type(e).__name__}: {e}")


def demo(cls):
    print("=" * 70)
    print(f"{cls.__name__} com 5 vértices")
    print("=" * 70)
    g = cls(5)
    for i, nome in enumerate(["ana", "bia", "caio", "duda", "edu"]):
        g.setVertexLabel(i, nome)

    print("\n[Estado inicial]")
    call(g, "getVertexCount")
    call(g, "getEdgeCount")
    call(g, "isEmptyGraph")
    call(g, "isConnected")

    print("\n[Inserção de arestas]  0->1, 0->2, 1->2, 3->2, 2->4")
    for u, v in [(0, 1), (0, 2), (1, 2), (3, 2), (2, 4)]:
        call(g, "addEdge", u, v)
    call(g, "addEdge", 0, 1)  # repetida: idempotente
    call(g, "addEdge", 3, 3)  # laço: erro
    call(g, "addEdge", 0, 9)  # vértice inválido: erro
    call(g, "getEdgeCount")
    call(g, "hasEdge", 0, 1)
    call(g, "hasEdge", 1, 0)

    print("\n[Relações]")
    call(g, "isSuccessor", 0, 1)
    call(g, "isPredecessor", 0, 1)  # 0 é predecessor de 1 (existe a aresta 0 -> 1)
    call(g, "isPredecessor", 1, 0)
    call(g, "isDivergent", 0, 1, 0, 2)
    call(g, "isConvergent", 0, 2, 3, 2)
    call(g, "isConvergent", 0, 1, 0, 2)
    call(g, "isIncident", 3, 2, 2)
    call(g, "isIncident", 3, 2, 4)
    call(g, "isDivergent", 0, 1, 4, 0)  # aresta inexistente: erro

    print("\n[Graus]")
    for v in range(5):
        print(f"  v={v} ({g.getVertexLabel(v)}): in={g.getVertexInDegree(v)} out={g.getVertexOutDegree(v)}")

    print("\n[Pesos]")
    call(g, "setVertexWeight", 0, 3.0)
    call(g, "getVertexWeight", 0)
    call(g, "getEdgeWeight", 0, 1)
    call(g, "setEdgeWeight", 0, 1, 4.5)
    call(g, "getEdgeWeight", 0, 1)
    call(g, "getEdgeWeight", 1, 0)  # inexistente: erro
    call(g, "setEdgeWeight", 0, 1, float("nan"))  # erro

    print("\n[Propriedades]")
    call(g, "isConnected")
    call(g, "removeEdge", 2, 4)
    call(g, "isConnected")
    call(g, "removeEdge", 2, 4)  # já removida: erro
    call(g, "isCompleteGraph")

    print("\n[Grafo completo K3]")
    k = cls(3)
    for u in range(3):
        for v in range(3):
            if u != v:
                k.addEdge(u, v)
    call(k, "isCompleteGraph")
    call(k, "getEdgeCount")

    os.makedirs("output", exist_ok=True)
    path = f"output/demo_{cls.__name__}.gexf"
    g.exportToGEPHI(path)
    print(f"\n[Gephi] exportado para {path}\n")


if __name__ == "__main__":
    demo(AdjacencyMatrixGraph)
    demo(AdjacencyListGraph)

import random
import xml.etree.ElementTree as ET

import pytest

from grafolib import (
    AdjacencyListGraph,
    AdjacencyMatrixGraph,
    EdgeNotFoundError,
    InvalidVertexError,
    InvalidWeightError,
    SelfLoopError,
)

IMPLS = [AdjacencyMatrixGraph, AdjacencyListGraph]


def check_consistency(g):
    n = g.getVertexCount()
    m = g.getEdgeCount()
    assert m == sum(g.getVertexOutDegree(v) for v in range(n))
    assert m == sum(g.getVertexInDegree(v) for v in range(n))
    assert m == len(g.getEdges())


@pytest.fixture(params=IMPLS, ids=lambda c: c.__name__)
def G(request):
    return request.param


# ----------------------------------------------------------- casos-limite
def test_grafo_vazio_e_um_vertice(G):
    g0 = G(0)
    assert g0.getVertexCount() == 0
    assert g0.isEmptyGraph() and g0.isConnected() and g0.isCompleteGraph()
    g1 = G(1)
    assert g1.isConnected() and g1.isCompleteGraph() and g1.isEmptyGraph()


def test_construtor_invalido(G):
    with pytest.raises(ValueError):
        G(-1)


@pytest.mark.parametrize("bad", [-1, 3, 1.5, "0", True])
def test_vertice_invalido(G, bad):
    g = G(3)
    with pytest.raises(InvalidVertexError):
        g.addEdge(bad, 0)
    with pytest.raises(InvalidVertexError):
        g.hasEdge(0, bad)
    with pytest.raises(InvalidVertexError):
        g.getVertexWeight(bad)


def test_laco_proibido(G):
    g = G(3)
    with pytest.raises(SelfLoopError):
        g.addEdge(1, 1)
    assert g.getEdgeCount() == 0


def test_addEdge_idempotente(G):
    g = G(3)
    g.addEdge(0, 1)
    g.setEdgeWeight(0, 1, 7.0)
    g.addEdge(0, 1)
    assert g.getEdgeCount() == 1
    assert g.getEdgeWeight(0, 1) == 7.0
    check_consistency(g)


def test_remove_e_reinsere(G):
    g = G(3)
    g.addEdge(0, 1)
    g.setEdgeWeight(0, 1, 5.0)
    g.removeEdge(0, 1)
    assert not g.hasEdge(0, 1)
    with pytest.raises(EdgeNotFoundError):
        g.getEdgeWeight(0, 1)
    with pytest.raises(EdgeNotFoundError):
        g.removeEdge(0, 1)
    g.addEdge(0, 1)
    assert g.getEdgeWeight(0, 1) == 1.0  # peso volta ao padrão
    check_consistency(g)


def test_direcao(G):
    g = G(2)
    g.addEdge(0, 1)
    assert g.hasEdge(0, 1) and not g.hasEdge(1, 0)
    assert g.isSuccessor(0, 1) and not g.isSuccessor(1, 0)
    # enunciado 2.4: isPredecessor(u,v) é verdadeiro quando existe a aresta (u, v)
    assert g.isPredecessor(0, 1) and not g.isPredecessor(1, 0)
    for u in range(2):
        for v in range(2):
            assert g.isPredecessor(u, v) == g.isSuccessor(u, v) == g.hasEdge(u, v)
    assert g.getVertexOutDegree(0) == 1 and g.getVertexInDegree(1) == 1


# ------------------------------------------------------------------ pesos
def test_pesos(G):
    g = G(3)
    assert g.getVertexWeight(0) == 0.0
    g.setVertexWeight(0, 2.5)
    assert g.getVertexWeight(0) == 2.5
    g.addEdge(0, 2)
    assert g.getEdgeWeight(0, 2) == 1.0
    g.setEdgeWeight(0, 2, 0.0)  # peso zero é válido
    assert g.hasEdge(0, 2) and g.getEdgeWeight(0, 2) == 0.0
    with pytest.raises(EdgeNotFoundError):
        g.setEdgeWeight(2, 0, 1.0)
    for bad in [float("nan"), float("inf"), "x", None]:
        with pytest.raises(InvalidWeightError):
            g.setEdgeWeight(0, 2, bad)
        with pytest.raises(InvalidWeightError):
            g.setVertexWeight(1, bad)


# -------------------------------------------------------------- relações
def test_divergente_convergente_incidente(G):
    g = G(4)
    for u, v in [(0, 1), (0, 2), (3, 2)]:
        g.addEdge(u, v)
    assert g.isDivergent(0, 1, 0, 2)
    assert not g.isDivergent(0, 2, 3, 2)
    assert g.isConvergent(0, 2, 3, 2)
    assert not g.isConvergent(0, 1, 0, 2)
    assert not g.isDivergent(0, 1, 0, 1)  # mesma aresta
    assert not g.isConvergent(0, 1, 0, 1)
    with pytest.raises(EdgeNotFoundError):
        g.isDivergent(0, 1, 1, 0)
    assert g.isIncident(0, 1, 0) and g.isIncident(0, 1, 1)
    assert not g.isIncident(0, 1, 2)
    with pytest.raises(EdgeNotFoundError):
        g.isIncident(1, 2, 1)


# ------------------------------------------------------------ propriedades
def test_completo(G):
    n = 4
    g = G(n)
    for u in range(n):
        for v in range(n):
            if u != v:
                assert not g.isCompleteGraph()
                g.addEdge(u, v)
    assert g.isCompleteGraph() and g.getEdgeCount() == n * (n - 1)
    g.removeEdge(2, 1)
    assert not g.isCompleteGraph()


def test_conectividade_fraca(G):
    g = G(4)
    g.addEdge(0, 1)
    g.addEdge(2, 1)  # 2 só alcança 1; conectividade fraca ignora direção
    assert not g.isConnected()
    g.addEdge(3, 2)
    assert g.isConnected()
    g.removeEdge(2, 1)
    assert not g.isConnected()


# --------------------------------------------- equivalência entre representações
@pytest.mark.parametrize("seed", range(20))
def test_equivalencia_aleatoria(seed):
    rng = random.Random(seed)
    n = rng.randint(1, 8)
    a, b = AdjacencyMatrixGraph(n), AdjacencyListGraph(n)

    def both(op, *args):
        results = []
        for g in (a, b):
            try:
                results.append(("ok", getattr(g, op)(*args)))
            except Exception as e:  # noqa: BLE001
                results.append(("err", type(e)))
        assert results[0] == results[1], (op, args, results)

    for _ in range(200):
        u, v = rng.randrange(-1, n + 1), rng.randrange(-1, n + 1)
        op = rng.choice(["addEdge", "removeEdge", "setEdgeWeight", "setVertexWeight"])
        if op == "setEdgeWeight":
            both(op, u, v, rng.uniform(0, 10))
        elif op == "setVertexWeight":
            both(op, u, rng.uniform(0, 10))
        else:
            both(op, u, v)
        both("hasEdge", u, v)
        both("getEdgeWeight", u, v)

    both("getEdgeCount")
    both("isEmptyGraph")
    both("isCompleteGraph")
    both("isConnected")
    for u in range(n):
        both("getVertexInDegree", u)
        both("getVertexOutDegree", u)
        both("getVertexWeight", u)
        assert sorted(a.getSuccessors(u)) == sorted(b.getSuccessors(u))
        assert sorted(a.getPredecessors(u)) == sorted(b.getPredecessors(u))
        for v in range(n):
            both("isSuccessor", u, v)
            both("isPredecessor", u, v)
    assert sorted(a.getEdges()) == sorted(b.getEdges())
    check_consistency(a)
    check_consistency(b)


# ------------------------------------------------------------------ Gephi
def test_export_gephi(G, tmp_path):
    g = G(3)
    g.setVertexLabel(0, "alice")
    g.setVertexWeight(1, 4.0)
    g.addEdge(0, 1)
    g.setEdgeWeight(0, 1, 3.5)
    g.addEdge(2, 0)
    path = tmp_path / "g.gexf"
    g.exportToGEPHI(str(path), {"pagerank": [0.1, 0.2, 0.7]})

    ns = {"g": "http://gexf.net/1.3"}
    root = ET.parse(path).getroot()
    graph = root.find("g:graph", ns)
    assert graph.get("defaultedgetype") == "directed"
    nodes = graph.findall("g:nodes/g:node", ns)
    edges = graph.findall("g:edges/g:edge", ns)
    assert len(nodes) == 3 and len(edges) == 2
    assert nodes[0].get("label") == "alice"
    e01 = [e for e in edges if e.get("source") == "0" and e.get("target") == "1"]
    assert len(e01) == 1 and float(e01[0].get("weight")) == 3.5

"""Testes do parser, do builder e dos algoritmos com dados pequenos feitos à mão."""

from pathlib import Path

import pytest

from algorithms.communities import label_propagation, modularity
from algorithms.pagerank import pagerank
from algorithms.stats import graph_stats, weak_components
from builder.build_graphs import build
from grafolib import AdjacencyListGraph, AdjacencyMatrixGraph
from parser.parse_raw import parse

RAW = Path(__file__).parent / "fixtures" / "raw"


@pytest.fixture(scope="module")
def parsed():
    return parse(RAW)


# ----------------------------------------------------------------- parser
def edges_of(rows, kind):
    return sorted((r["source_login"], r["target_login"]) for r in rows if r["type"] == kind)


def test_comentario_vira_aresta_para_autor(parsed):
    rows, _ = parsed
    assert edges_of(rows, "comment") == [("alice", "bob"), ("carol", "bob")]


def test_descartes(parsed):
    _, rep = parsed
    d = rep.discarded
    assert d["self_comment"] == 1  # bob comenta a própria issue
    assert d["self_close"] == 1  # alice fecha a própria issue
    assert d["self_merge"] == 1  # bob faz merge do próprio PR
    assert d["self_review"] == 1  # carol revisa o próprio PR
    assert d["bot"] == 2  # issue aberta pelo bot + comentário do bot
    assert d["deleted_account"] == 2  # user nulo + ghost
    assert d["duplicate"] == 1
    assert d["review_pending"] == 1
    assert d["out_of_period"] == 2  # issue #6 aberta em 2024 + comentário de 2027
    assert "dependabot[bot]" in rep.bots


def test_review_e_aprovacao_nao_duplicam(parsed):
    rows, _ = parsed
    assert edges_of(rows, "review") == [("alice", "carol"), ("bob", "carol")]
    assert all(r["weight"] == 4 for r in rows if r["type"] == "review")


def test_close_e_merge(parsed):
    rows, _ = parsed
    assert edges_of(rows, "close") == [("alice", "bob")]
    assert edges_of(rows, "merge") == [("alice", "carol")]


# ---------------------------------------------------------------- builder
@pytest.mark.parametrize("cls", [AdjacencyListGraph, AdjacencyMatrixGraph])
def test_builder_pesos_acumulados(parsed, cls):
    gs = build(parsed[0], cls)
    assert gs.logins == ["alice", "bob", "carol"]
    a, b, c = (gs.index[x] for x in gs.logins)
    cons = gs.graphs["consolidado"]
    assert cons.getEdgeWeight(a, b) == 2 + 3
    assert cons.getEdgeWeight(a, c) == 4 + 5
    assert cons.getEdgeWeight(b, c) == 4
    assert cons.getEdgeWeight(c, b) == 2
    assert cons.getEdgeCount() == 4
    assert gs.graphs["discussoes"].getEdgeCount() == 2
    assert gs.graphs["issues"].getEdgeCount() == 1
    assert gs.graphs["revisao"].getEdgeWeight(a, c) == 9
    # peso de vértice = itens abertos no período
    assert [cons.getVertexWeight(v) for v in range(3)] == [1.0, 2.0, 1.0]
    assert cons.getVertexLabel(a) == "alice"


def test_consolidado_e_soma_dos_especificos(parsed):
    gs = build(parsed[0])
    total = sum(sum(w for *_, w in gs.graphs[k].getEdges()) for k in ("discussoes", "issues", "revisao"))
    assert total == sum(w for *_, w in gs.graphs["consolidado"].getEdges())


# --------------------------------------------------------------- PageRank
def make(n, edges, cls=AdjacencyListGraph):
    g = cls(n)
    for e in edges:
        u, v = e[0], e[1]
        g.addEdge(u, v)
        if len(e) == 3:
            g.setEdgeWeight(u, v, e[2])
    return g


def test_pagerank_ciclo_uniforme():
    pr, _ = pagerank(make(3, [(0, 1), (1, 2), (2, 0)]))
    assert pr == pytest.approx([1 / 3] * 3, abs=1e-6)


def test_pagerank_estrela_valor_calculado_a_mao():
    # folhas 1,2,3 -> centro 0 (centro é dangling). Solução analítica:
    # L = 0.15/4 + 0.85*c/4 ; 3L + c = 1  =>  c = 0.8875/1.6375
    pr, _ = pagerank(make(4, [(1, 0), (2, 0), (3, 0)]))
    c = 0.8875 / 1.6375
    assert sum(pr) == pytest.approx(1.0)
    assert pr[0] == pytest.approx(c, abs=1e-5)
    assert pr[1] == pytest.approx((1 - c) / 3, abs=1e-5)


def test_pagerank_peso_importa_e_transposto():
    g = make(3, [(0, 1, 9.0), (0, 2, 1.0)])
    pr, _ = pagerank(g)
    assert pr[1] > pr[2]
    pr_unw, _ = pagerank(g, weighted=False)
    assert pr_unw[1] == pytest.approx(pr_unw[2])
    prt, _ = pagerank(g, transpose=True)
    assert prt[0] == max(prt)  # quem age vira o mais "importante" no transposto


def test_pagerank_matriz_igual_lista():
    edges = [(0, 1, 2.0), (1, 2, 3.0), (2, 0, 1.0), (3, 2, 5.0)]
    a, _ = pagerank(make(4, edges, AdjacencyListGraph))
    b, _ = pagerank(make(4, edges, AdjacencyMatrixGraph))
    assert a == pytest.approx(b)


# ------------------------------------------------------------- comunidades
def dois_triangulos():
    return make(6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (2, 3)])


def test_modularidade_calculada_a_mao():
    # W = 7, W_in = 3 por triângulo, D = 7 por comunidade:
    # Q = 2 * (3/7 - (7/14)^2) = 5/14
    assert modularity(dois_triangulos(), [0, 0, 0, 1, 1, 1]) == pytest.approx(5 / 14)
    assert modularity(dois_triangulos(), [0] * 6) == pytest.approx(0.0)


@pytest.mark.parametrize("seed", range(10))
def test_label_propagation_dois_triangulos(seed):
    labels, _ = label_propagation(dois_triangulos(), seed=seed)
    assert labels[0] == labels[1]
    assert labels[3] == labels[4] == labels[5]
    # deve achar 2 comunidades (ou, em seeds azaradas, juntar tudo)
    assert len(set(labels)) in (1, 2)


def test_label_propagation_vertice_isolado():
    labels, _ = label_propagation(make(3, [(0, 1)]))
    assert labels[0] == labels[1] != labels[2]


# ------------------------------------------------------------- estatísticas
def test_stats():
    g = make(5, [(0, 1), (1, 2), (3, 4)])
    comp = weak_components(g)
    assert comp[0] == comp[1] == comp[2] != comp[3] == comp[4]
    s = graph_stats(g)
    assert s["componentes_fracos"] == 2 and s["maior_componente"] == 3
    assert s["densidade"] == pytest.approx(3 / 20)


def test_spearman():
    from algorithms.stats import spearman

    assert spearman([1, 2, 3, 4], [10, 20, 30, 40]) == pytest.approx(1.0)
    assert spearman([1, 2, 3, 4], [4, 3, 2, 1]) == pytest.approx(-1.0)
    assert spearman([1, 2, 3], [1, 4, 9]) == pytest.approx(1.0)  # monotônica, não linear

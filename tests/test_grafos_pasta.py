"""Testes da pasta grafos/: o exemplo pequeno das explicações e o gerador."""

from pathlib import Path

import pytest

from algorithms.pagerank import pagerank
from builder.build_graphs import build
from parser.parse_raw import WEIGHTS

EVENTOS = [
    ("open", "beto", "", 10), ("comment", "ana", "beto", 10), ("comment", "caio", "beto", 10),
    ("review", "ana", "beto", 10), ("review", "caio", "beto", 10), ("review", "caio", "beto", 10),
    ("merge", "ana", "beto", 10),
    ("open", "duda", "", 11), ("comment", "beto", "duda", 11), ("comment", "ana", "duda", 11),
    ("close", "ana", "duda", 11),
    ("open", "beto", "", 12), ("close", "caio", "beto", 12),
    ("open", "caio", "", 13), ("review", "ana", "caio", 13), ("merge", "ana", "caio", 13),
    ("comment", "duda", "caio", 13),
]


@pytest.fixture
def gs():
    rows = [dict(source_login=s, target_login=t, type=k, weight=WEIGHTS[k], timestamp="2026-01-01T00:00:00Z",
                 item_number=n, event_id=str(i)) for i, (k, s, t, n) in enumerate(EVENTOS)]
    return build(rows)


def arestas(gs, nome):
    return {(gs.logins[u], gs.logins[v]): w for u, v, w in gs.graphs[nome].getEdges()}


def test_exemplo_das_explicacoes(gs):
    assert arestas(gs, "discussoes") == {("ana", "beto"): 2, ("caio", "beto"): 2, ("beto", "duda"): 2,
                                         ("ana", "duda"): 2, ("duda", "caio"): 2}
    assert arestas(gs, "issues") == {("ana", "duda"): 3, ("caio", "beto"): 3}
    assert arestas(gs, "revisao") == {("ana", "beto"): 9, ("caio", "beto"): 8, ("ana", "caio"): 9}
    assert arestas(gs, "consolidado") == {("ana", "beto"): 11, ("caio", "beto"): 13, ("beto", "duda"): 2,
                                          ("ana", "duda"): 5, ("duda", "caio"): 2, ("ana", "caio"): 9}
    assert [gs.graphs["consolidado"].getVertexWeight(v) for v in range(4)] == [0, 2, 1, 1]


def test_consolidado_e_soma_dos_especificos(gs):
    soma = {}
    for nome in ("discussoes", "issues", "revisao"):
        for e, w in arestas(gs, nome).items():
            soma[e] = soma.get(e, 0) + w
    assert soma == arestas(gs, "consolidado")


def test_pagerank_revisao_primeira_iteracao_a_mao(gs):
    pr1, _ = pagerank(gs.graphs["revisao"], max_iter=1)
    assert pr1 == pytest.approx([0.14375, 0.4625, 0.25, 0.14375])


def test_gerador_cria_arquivos(tmp_path):
    from grafos.exemplo_sintetico import gerar as gerar_sint
    from grafos.gerar_grafos import gerar
    from parser.parse_raw import write_csv

    csv_path = tmp_path / "i.csv"
    write_csv(gerar_sint(seed=1, n_itens=60), csv_path)
    gerar(csv_path, tmp_path / "out", k=30, aviso="teste")
    for nome in ("discussoes", "issues", "revisao", "consolidado"):
        for arq in ("grafo.gexf", "arestas.csv", "figura.png", "resultados.md"):
            assert (tmp_path / "out" / nome / arq).stat().st_size > 0
    assert (tmp_path / "out" / "resumo.md").exists() and (tmp_path / "out" / "painel.png").exists()

# Resultados: Consolidado (soma de todas as interações)


Gerado automaticamente por `python -m grafos.gerar_grafos`. A explicação conceitual deste
grafo está em [`../../consolidado.md`](../../consolidado.md) (ou em `grafos/consolidado.md`).

## Estatísticas

| Medida | Valor |
|---|---|
| Vértices (mapa global, todos os grafos) | 1601 |
| Vértices ativos (com pelo menos uma aresta aqui) | 1481 |
| Arestas | 2689 |
| Densidade E / (n(n-1)) | 0.001050 |
| Componentes fracamente conexos (inclui isolados) | 169 |
| Maior componente fraco | 1379 |
| Grau de entrada máximo | 54 |
| Grau de saída máximo | 264 |
| Peso total das arestas | 34924 |

## Quem mais RECEBE interações (PageRank no grafo original, 55 iterações)

| # | login | valor |
|---|---|---|
| 1 | `cakedev0` | 0.02078 |
| 2 | `ogrisel` | 0.01733 |
| 3 | `lorentzenchr` | 0.01726 |
| 4 | `jeremiedbb` | 0.01690 |
| 5 | `betatim` | 0.01589 |
| 6 | `lesteve` | 0.01492 |
| 7 | `AnneBeyer` | 0.01449 |
| 8 | `david-cortes-intel` | 0.01381 |
| 9 | `DeaMariaLeon` | 0.01268 |
| 10 | `scikit-learn-bot` | 0.01105 |

## Quem mais AGE (PageRank no grafo transposto)

| # | login | valor |
|---|---|---|
| 1 | `ogrisel` | 0.10624 |
| 2 | `lorentzenchr` | 0.08519 |
| 3 | `jeremiedbb` | 0.06969 |
| 4 | `lesteve` | 0.05668 |
| 5 | `betatim` | 0.04781 |
| 6 | `virchan` | 0.04386 |
| 7 | `OmarManzoor` | 0.04048 |
| 8 | `StefanieSenger` | 0.03886 |
| 9 | `lucyleeow` | 0.03666 |
| 10 | `cakedev0` | 0.03505 |

## Grau ponderado

Entrada (soma dos pesos recebidos):

| # | login | valor |
|---|---|---|
| 1 | `lorentzenchr` | 2776 |
| 2 | `scikit-learn-bot` | 2389 |
| 3 | `cakedev0` | 2173 |
| 4 | `FrancoisPgm` | 1745 |
| 5 | `jeremiedbb` | 1704 |
| 6 | `AnneBeyer` | 1595 |
| 7 | `DeaMariaLeon` | 1361 |
| 8 | `ogrisel` | 1355 |
| 9 | `lucyleeow` | 1236 |
| 10 | `StefanieSenger` | 1084 |

Saída (soma dos pesos emitidos):

| # | login | valor |
|---|---|---|
| 1 | `ogrisel` | 5618 |
| 2 | `jeremiedbb` | 4634 |
| 3 | `lesteve` | 3155 |
| 4 | `lorentzenchr` | 3127 |
| 5 | `betatim` | 1886 |
| 6 | `StefanieSenger` | 1817 |
| 7 | `virchan` | 1722 |
| 8 | `cakedev0` | 1602 |
| 9 | `OmarManzoor` | 1459 |
| 10 | `lucyleeow` | 1311 |

## Volume × importância e efeito do peso

| Comparação | Valor |
|---|---|
| Spearman PageRank × volume (itens abertos) | 0.358 |
| Spearman PageRank × grau de entrada ponderado | 0.890 |
| Spearman PageRank com peso × sem peso | 0.968 |
| Top-10 em comum, com peso × sem peso | 9 de 10 |

## Comunidades (propagação de rótulos, 10 seeds)

Modularidade Q = 0.053 ± 0.059; melhor seed = 4 (Q = 0.221),
com 116 comunidades entre os vértices ativos.

| Comunidade | Tamanho | Membros de maior PageRank |
|---|---|---|
| 0 | 706 | `cakedev0`, `ogrisel`, `lorentzenchr`, `betatim`, `lesteve` |
| 1 | 484 | `jeremiedbb`, `AnneBeyer`, `DeaMariaLeon`, `StefanieSenger`, `FrancoisPgm` |
| 2 | 11 | `shipitdev`, `Osamaali313`, `InfinitePraveen`, `rodrigoheniquesouza`, `CHENNA-NAGESH` |
| 3 | 8 | `MiniX16`, `dubekeshav`, `CodingSelim`, `Kayvan-Zahiri`, `VirajMishra1` |
| 7 | 5 | `sroener`, `Aaraviitkgp`, `Shu6136713`, `BillyLjm`, `dev121-python` |

## Figura

![consolidado](figura.png)

A figura mostra só o núcleo: os 120 vértices ativos de maior grau ponderado total.
Tamanho = PageRank, cor = comunidade (cinza = comunidades fora das 9 maiores),
espessura da seta = peso (escala log). O grafo completo está em `grafo.gexf`.

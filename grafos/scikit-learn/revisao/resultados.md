# Resultados: Revisão e integração (review 4, merge 5)


Gerado automaticamente por `python -m grafos.gerar_grafos`. A explicação conceitual deste
grafo está em [`../../revisao.md`](../../revisao.md) (ou em `grafos/revisao.md`).

## Estatísticas

| Medida | Valor |
|---|---|
| Vértices (mapa global, todos os grafos) | 1597 |
| Vértices ativos (com pelo menos uma aresta aqui) | 396 |
| Arestas | 858 |
| Densidade E / (n(n-1)) | 0.000337 |
| Componentes fracamente conexos (inclui isolados) | 1213 |
| Maior componente fraco | 369 |
| Grau de entrada máximo | 24 |
| Grau de saída máximo | 119 |
| Peso total das arestas | 20835 |

## Quem mais RECEBE interações (PageRank no grafo original, 28 iterações)

| # | login | valor |
|---|---|---|
| 1 | `cakedev0` | 0.00858 |
| 2 | `jeremiedbb` | 0.00662 |
| 3 | `lorentzenchr` | 0.00597 |
| 4 | `DeaMariaLeon` | 0.00565 |
| 5 | `ogrisel` | 0.00563 |
| 6 | `AnneBeyer` | 0.00558 |
| 7 | `FrancoisPgm` | 0.00422 |
| 8 | `lucyleeow` | 0.00333 |
| 9 | `lesteve` | 0.00320 |
| 10 | `StefanieSenger` | 0.00320 |

## Quem mais AGE (PageRank no grafo transposto)

| # | login | valor |
|---|---|---|
| 1 | `ogrisel` | 0.07800 |
| 2 | `lorentzenchr` | 0.05205 |
| 3 | `jeremiedbb` | 0.04750 |
| 4 | `virchan` | 0.04648 |
| 5 | `lesteve` | 0.03767 |
| 6 | `OmarManzoor` | 0.03423 |
| 7 | `betatim` | 0.03328 |
| 8 | `StefanieSenger` | 0.03042 |
| 9 | `lucyleeow` | 0.02479 |
| 10 | `adrinjalali` | 0.02333 |

## Grau ponderado

Entrada (soma dos pesos recebidos):

| # | login | valor |
|---|---|---|
| 1 | `lorentzenchr` | 2188 |
| 2 | `FrancoisPgm` | 1595 |
| 3 | `cakedev0` | 1560 |
| 4 | `jeremiedbb` | 1386 |
| 5 | `AnneBeyer` | 1305 |
| 6 | `lucyleeow` | 1017 |
| 7 | `DeaMariaLeon` | 969 |
| 8 | `StefanieSenger` | 856 |
| 9 | `ogrisel` | 825 |
| 10 | `lesteve` | 629 |

Saída (soma dos pesos emitidos):

| # | login | valor |
|---|---|---|
| 1 | `ogrisel` | 3307 |
| 2 | `jeremiedbb` | 2907 |
| 3 | `lorentzenchr` | 1664 |
| 4 | `lesteve` | 1582 |
| 5 | `virchan` | 1437 |
| 6 | `OmarManzoor` | 1298 |
| 7 | `StefanieSenger` | 1195 |
| 8 | `betatim` | 1055 |
| 9 | `lucyleeow` | 904 |
| 10 | `cakedev0` | 888 |

## Volume × importância e efeito do peso

| Comparação | Valor |
|---|---|
| Spearman PageRank × volume (itens abertos) | 0.489 |
| Spearman PageRank × grau de entrada ponderado | 0.993 |
| Spearman PageRank com peso × sem peso | 0.999 |
| Top-10 em comum, com peso × sem peso | 8 de 10 |

## Comunidades (propagação de rótulos, 10 seeds)

Modularidade Q = 0.021 ± 0.001; melhor seed = 1 (Q = 0.023),
com 19 comunidades entre os vértices ativos.

| Comunidade | Tamanho | Membros de maior PageRank |
|---|---|---|
| 0 | 347 | `cakedev0`, `jeremiedbb`, `lorentzenchr`, `DeaMariaLeon`, `ogrisel` |
| 1 | 7 | `CodingSelim`, `Kayvan-Zahiri`, `MiniX16`, `VirajMishra1`, `dubekeshav` |
| 2 | 5 | `jberg5`, `XVX-016`, `r266-tech`, `gounthar`, `themavik` |
| 3 | 4 | `prady0t`, `lucascolley`, `dhruvatr`, `Daniel15568` |
| 4 | 3 | `ThebishAhmad`, `roydonsequeira`, `codeitwithaayush` |

## Figura

![revisao](figura.png)

A figura mostra só o núcleo: os 120 vértices ativos de maior grau ponderado total.
Tamanho = PageRank, cor = comunidade (cinza = comunidades fora das 9 maiores),
espessura da seta = peso (escala log). O grafo completo está em `grafo.gexf`.

# Resultados: Revisão e integração (review 4, merge 5)


Gerado automaticamente por `python -m grafos.gerar_grafos`. A explicação conceitual deste
grafo está em [`../../revisao.md`](../../revisao.md) (ou em `grafos/revisao.md`).

## Estatísticas

| Medida | Valor |
|---|---|
| Vértices (mapa global, todos os grafos) | 1601 |
| Vértices ativos (com pelo menos uma aresta aqui) | 397 |
| Arestas | 867 |
| Densidade E / (n(n-1)) | 0.000338 |
| Componentes fracamente conexos (inclui isolados) | 1216 |
| Maior componente fraco | 370 |
| Grau de entrada máximo | 24 |
| Grau de saída máximo | 120 |
| Peso total das arestas | 22446 |

## Quem mais RECEBE interações (PageRank no grafo original, 25 iterações)

| # | login | valor |
|---|---|---|
| 1 | `cakedev0` | 0.00789 |
| 2 | `jeremiedbb` | 0.00578 |
| 3 | `lorentzenchr` | 0.00539 |
| 4 | `ogrisel` | 0.00537 |
| 5 | `DeaMariaLeon` | 0.00525 |
| 6 | `AnneBeyer` | 0.00510 |
| 7 | `FrancoisPgm` | 0.00353 |
| 8 | `scikit-learn-bot` | 0.00309 |
| 9 | `lucyleeow` | 0.00302 |
| 10 | `lesteve` | 0.00297 |

## Quem mais AGE (PageRank no grafo transposto)

| # | login | valor |
|---|---|---|
| 1 | `ogrisel` | 0.07811 |
| 2 | `lorentzenchr` | 0.05205 |
| 3 | `jeremiedbb` | 0.04756 |
| 4 | `virchan` | 0.04643 |
| 5 | `lesteve` | 0.03769 |
| 6 | `OmarManzoor` | 0.03423 |
| 7 | `betatim` | 0.03330 |
| 8 | `StefanieSenger` | 0.03041 |
| 9 | `lucyleeow` | 0.02479 |
| 10 | `adrinjalali` | 0.02332 |

## Grau ponderado

Entrada (soma dos pesos recebidos):

| # | login | valor |
|---|---|---|
| 1 | `lorentzenchr` | 2188 |
| 2 | `scikit-learn-bot` | 1611 |
| 3 | `FrancoisPgm` | 1595 |
| 4 | `cakedev0` | 1560 |
| 5 | `jeremiedbb` | 1386 |
| 6 | `AnneBeyer` | 1305 |
| 7 | `lucyleeow` | 1017 |
| 8 | `DeaMariaLeon` | 969 |
| 9 | `StefanieSenger` | 856 |
| 10 | `ogrisel` | 825 |

Saída (soma dos pesos emitidos):

| # | login | valor |
|---|---|---|
| 1 | `ogrisel` | 4080 |
| 2 | `jeremiedbb` | 3433 |
| 3 | `lesteve` | 1703 |
| 4 | `lorentzenchr` | 1664 |
| 5 | `virchan` | 1445 |
| 6 | `OmarManzoor` | 1298 |
| 7 | `StefanieSenger` | 1240 |
| 8 | `betatim` | 1113 |
| 9 | `cakedev0` | 924 |
| 10 | `lucyleeow` | 904 |

## Volume × importância e efeito do peso

| Comparação | Valor |
|---|---|
| Spearman PageRank × volume (itens abertos) | 0.490 |
| Spearman PageRank × grau de entrada ponderado | 0.993 |
| Spearman PageRank com peso × sem peso | 0.999 |
| Top-10 em comum, com peso × sem peso | 7 de 10 |

## Comunidades (propagação de rótulos, 10 seeds)

Modularidade Q = 0.058 ± 0.078; melhor seed = 5 (Q = 0.207),
com 23 comunidades entre os vértices ativos.

| Comunidade | Tamanho | Membros de maior PageRank |
|---|---|---|
| 0 | 174 | `cakedev0`, `lorentzenchr`, `ogrisel`, `scikit-learn-bot`, `betatim` |
| 1 | 163 | `jeremiedbb`, `DeaMariaLeon`, `AnneBeyer`, `FrancoisPgm`, `lucyleeow` |
| 2 | 9 | `shipitdev`, `Osamaali313`, `InfinitePraveen`, `Ayush-0918`, `CHENNA-NAGESH` |
| 3 | 7 | `CodingSelim`, `Kayvan-Zahiri`, `MiniX16`, `VirajMishra1`, `dubekeshav` |
| 4 | 4 | `XVX-016`, `r266-tech`, `gounthar`, `themavik` |

## Figura

![revisao](figura.png)

A figura mostra só o núcleo: os 120 vértices ativos de maior grau ponderado total.
Tamanho = PageRank, cor = comunidade (cinza = comunidades fora das 9 maiores),
espessura da seta = peso (escala log). O grafo completo está em `grafo.gexf`.

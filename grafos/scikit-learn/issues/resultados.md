# Resultados: Gerenciamento de issues (fechamento, peso 3)


Gerado automaticamente por `python -m grafos.gerar_grafos`. A explicação conceitual deste
grafo está em [`../../issues.md`](../../issues.md) (ou em `grafos/issues.md`).

## Estatísticas

| Medida | Valor |
|---|---|
| Vértices (mapa global, todos os grafos) | 1597 |
| Vértices ativos (com pelo menos uma aresta aqui) | 313 |
| Arestas | 393 |
| Densidade E / (n(n-1)) | 0.000154 |
| Componentes fracamente conexos (inclui isolados) | 1285 |
| Maior componente fraco | 313 |
| Grau de entrada máximo | 6 |
| Grau de saída máximo | 109 |
| Peso total das arestas | 1410 |

## Quem mais RECEBE interações (PageRank no grafo original, 7 iterações)

| # | login | valor |
|---|---|---|
| 1 | `amueller` | 0.00133 |
| 2 | `betatim` | 0.00127 |
| 3 | `RoboDevelopX` | 0.00125 |
| 4 | `Remi-Gau` | 0.00093 |
| 5 | `mathewOracle` | 0.00093 |
| 6 | `vashita-pandey` | 0.00091 |
| 7 | `david-cortes-intel` | 0.00088 |
| 8 | `jeremiedbb` | 0.00086 |
| 9 | `ogrisel` | 0.00084 |
| 10 | `lorentzenchr` | 0.00083 |

## Quem mais AGE (PageRank no grafo transposto)

| # | login | valor |
|---|---|---|
| 1 | `lesteve` | 0.08940 |
| 2 | `lorentzenchr` | 0.06864 |
| 3 | `jeremiedbb` | 0.06798 |
| 4 | `ogrisel` | 0.06353 |
| 5 | `virchan` | 0.03936 |
| 6 | `betatim` | 0.03099 |
| 7 | `adrinjalali` | 0.02426 |
| 8 | `OmarManzoor` | 0.02259 |
| 9 | `StefanieSenger` | 0.01240 |
| 10 | `thomasjpfan` | 0.01135 |

## Grau ponderado

Entrada (soma dos pesos recebidos):

| # | login | valor |
|---|---|---|
| 1 | `ogrisel` | 42 |
| 2 | `amueller` | 33 |
| 3 | `cakedev0` | 33 |
| 4 | `david-cortes-intel` | 30 |
| 5 | `lesteve` | 27 |
| 6 | `lorentzenchr` | 24 |
| 7 | `swamy18` | 21 |
| 8 | `DeaMariaLeon` | 18 |
| 9 | `glemaitre` | 18 |
| 10 | `itamarst` | 18 |

Saída (soma dos pesos emitidos):

| # | login | valor |
|---|---|---|
| 1 | `lorentzenchr` | 399 |
| 2 | `jeremiedbb` | 276 |
| 3 | `lesteve` | 141 |
| 4 | `ogrisel` | 99 |
| 5 | `virchan` | 96 |
| 6 | `betatim` | 81 |
| 7 | `cakedev0` | 75 |
| 8 | `StefanieSenger` | 54 |
| 9 | `adrinjalali` | 54 |
| 10 | `OmarManzoor` | 39 |

## Volume × importância e efeito do peso

| Comparação | Valor |
|---|---|
| Spearman PageRank × volume (itens abertos) | 0.071 |
| Spearman PageRank × grau de entrada ponderado | 0.995 |
| Spearman PageRank com peso × sem peso | 1.000 |
| Top-10 em comum, com peso × sem peso | 8 de 10 |

## Comunidades (propagação de rótulos, 10 seeds)

Modularidade Q = 0.571 ± 0.018; melhor seed = 7 (Q = 0.589),
com 12 comunidades entre os vértices ativos.

| Comunidade | Tamanho | Membros de maior PageRank |
|---|---|---|
| 0 | 103 | `amueller`, `lorentzenchr`, `jnothman`, `itamarst`, `rth` |
| 1 | 67 | `jeremiedbb`, `david-cortes`, `CSOAI-ORG`, `FrancoisPgm`, `blitchj` |
| 2 | 27 | `lesteve`, `Chaptyziok`, `digit50`, `direkkakkar319-ops`, `825pranav` |
| 3 | 20 | `cakedev0`, `lau0708`, `parthkale275`, `AbdulAliMamnun`, `CJLLM` |
| 4 | 19 | `david-cortes-intel`, `ogrisel`, `ETTAN93`, `mohit93725`, `vietnh1009` |

## Figura

![issues](figura.png)

A figura mostra só o núcleo: os 120 vértices ativos de maior grau ponderado total.
Tamanho = PageRank, cor = comunidade (cinza = comunidades fora das 9 maiores),
espessura da seta = peso (escala log). O grafo completo está em `grafo.gexf`.

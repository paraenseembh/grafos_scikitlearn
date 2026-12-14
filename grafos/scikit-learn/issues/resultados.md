# Resultados: Gerenciamento de issues (fechamento, peso 3)


Gerado automaticamente por `python -m grafos.gerar_grafos`. A explicação conceitual deste
grafo está em [`../../issues.md`](../../issues.md) (ou em `grafos/issues.md`).

## Estatísticas

| Medida | Valor |
|---|---|
| Vértices (mapa global, todos os grafos) | 1601 |
| Vértices ativos (com pelo menos uma aresta aqui) | 314 |
| Arestas | 401 |
| Densidade E / (n(n-1)) | 0.000157 |
| Componentes fracamente conexos (inclui isolados) | 1288 |
| Maior componente fraco | 314 |
| Grau de entrada máximo | 8 |
| Grau de saída máximo | 110 |
| Peso total das arestas | 1596 |

## Quem mais RECEBE interações (PageRank no grafo original, 6 iterações)

| # | login | valor |
|---|---|---|
| 1 | `scikit-learn-bot` | 0.00139 |
| 2 | `amueller` | 0.00131 |
| 3 | `betatim` | 0.00125 |
| 4 | `RoboDevelopX` | 0.00124 |
| 5 | `mathewOracle` | 0.00092 |
| 6 | `Remi-Gau` | 0.00092 |
| 7 | `vashita-pandey` | 0.00088 |
| 8 | `jeremiedbb` | 0.00085 |
| 9 | `david-cortes-intel` | 0.00084 |
| 10 | `lorentzenchr` | 0.00082 |

## Quem mais AGE (PageRank no grafo transposto)

| # | login | valor |
|---|---|---|
| 1 | `lesteve` | 0.08954 |
| 2 | `lorentzenchr` | 0.06860 |
| 3 | `jeremiedbb` | 0.06801 |
| 4 | `ogrisel` | 0.06360 |
| 5 | `virchan` | 0.03935 |
| 6 | `betatim` | 0.03100 |
| 7 | `adrinjalali` | 0.02427 |
| 8 | `OmarManzoor` | 0.02257 |
| 9 | `StefanieSenger` | 0.01243 |
| 10 | `thomasjpfan` | 0.01135 |

## Grau ponderado

Entrada (soma dos pesos recebidos):

| # | login | valor |
|---|---|---|
| 1 | `scikit-learn-bot` | 186 |
| 2 | `ogrisel` | 42 |
| 3 | `amueller` | 33 |
| 4 | `cakedev0` | 33 |
| 5 | `david-cortes-intel` | 30 |
| 6 | `lesteve` | 27 |
| 7 | `lorentzenchr` | 24 |
| 8 | `swamy18` | 21 |
| 9 | `DeaMariaLeon` | 18 |
| 10 | `glemaitre` | 18 |

Saída (soma dos pesos emitidos):

| # | login | valor |
|---|---|---|
| 1 | `lorentzenchr` | 405 |
| 2 | `jeremiedbb` | 303 |
| 3 | `lesteve` | 234 |
| 4 | `ogrisel` | 126 |
| 5 | `virchan` | 99 |
| 6 | `betatim` | 87 |
| 7 | `cakedev0` | 78 |
| 8 | `StefanieSenger` | 75 |
| 9 | `adrinjalali` | 54 |
| 10 | `OmarManzoor` | 39 |

## Volume × importância e efeito do peso

| Comparação | Valor |
|---|---|
| Spearman PageRank × volume (itens abertos) | 0.073 |
| Spearman PageRank × grau de entrada ponderado | 0.995 |
| Spearman PageRank com peso × sem peso | 1.000 |
| Top-10 em comum, com peso × sem peso | 9 de 10 |

## Comunidades (propagação de rótulos, 10 seeds)

Modularidade Q = 0.551 ± 0.012; melhor seed = 9 (Q = 0.567),
com 10 comunidades entre os vértices ativos.

| Comunidade | Tamanho | Membros de maior PageRank |
|---|---|---|
| 0 | 109 | `amueller`, `lorentzenchr`, `shipitdev`, `jnothman`, `banilo` |
| 1 | 69 | `jeremiedbb`, `itamarst`, `Erotemic`, `david-cortes`, `CSOAI-ORG` |
| 2 | 44 | `scikit-learn-bot`, `Remi-Gau`, `vashita-pandey`, `lesteve`, `mitalidaduria` |
| 3 | 20 | `lau0708`, `cakedev0`, `parthkale275`, `AbdulAliMamnun`, `CJLLM` |
| 4 | 19 | `david-cortes-intel`, `ogrisel`, `ETTAN93`, `mohit93725`, `vietnh1009` |

## Figura

![issues](figura.png)

A figura mostra só o núcleo: os 120 vértices ativos de maior grau ponderado total.
Tamanho = PageRank, cor = comunidade (cinza = comunidades fora das 9 maiores),
espessura da seta = peso (escala log). O grafo completo está em `grafo.gexf`.

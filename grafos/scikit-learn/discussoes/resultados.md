# Resultados: Discussões (comentários, peso 2)


Gerado automaticamente por `python -m grafos.gerar_grafos`. A explicação conceitual deste
grafo está em [`../../discussoes.md`](../../discussoes.md) (ou em `grafos/discussoes.md`).

## Estatísticas

| Medida | Valor |
|---|---|
| Vértices (mapa global, todos os grafos) | 1601 |
| Vértices ativos (com pelo menos uma aresta aqui) | 1344 |
| Arestas | 2205 |
| Densidade E / (n(n-1)) | 0.000861 |
| Componentes fracamente conexos (inclui isolados) | 310 |
| Maior componente fraco | 1234 |
| Grau de entrada máximo | 52 |
| Grau de saída máximo | 215 |
| Peso total das arestas | 10882 |

## Quem mais RECEBE interações (PageRank no grafo original, 54 iterações)

| # | login | valor |
|---|---|---|
| 1 | `betatim` | 0.01650 |
| 2 | `ogrisel` | 0.01647 |
| 3 | `cakedev0` | 0.01567 |
| 4 | `david-cortes-intel` | 0.01520 |
| 5 | `lorentzenchr` | 0.01468 |
| 6 | `lesteve` | 0.01455 |
| 7 | `jeremiedbb` | 0.01030 |
| 8 | `DeaMariaLeon` | 0.01025 |
| 9 | `AnneBeyer` | 0.01001 |
| 10 | `scikit-learn-bot` | 0.00936 |

## Quem mais AGE (PageRank no grafo transposto)

| # | login | valor |
|---|---|---|
| 1 | `ogrisel` | 0.08872 |
| 2 | `lorentzenchr` | 0.06920 |
| 3 | `lesteve` | 0.06012 |
| 4 | `jeremiedbb` | 0.05893 |
| 5 | `betatim` | 0.04439 |
| 6 | `cakedev0` | 0.03792 |
| 7 | `lucyleeow` | 0.03130 |
| 8 | `StefanieSenger` | 0.03106 |
| 9 | `AnneBeyer` | 0.02325 |
| 10 | `DeaMariaLeon` | 0.01546 |

## Grau ponderado

Entrada (soma dos pesos recebidos):

| # | login | valor |
|---|---|---|
| 1 | `scikit-learn-bot` | 592 |
| 2 | `cakedev0` | 580 |
| 3 | `lorentzenchr` | 564 |
| 4 | `ogrisel` | 488 |
| 5 | `betatim` | 394 |
| 6 | `DeaMariaLeon` | 374 |
| 7 | `lesteve` | 322 |
| 8 | `jeremiedbb` | 300 |
| 9 | `david-cortes-intel` | 298 |
| 10 | `AnneBeyer` | 284 |

Saída (soma dos pesos emitidos):

| # | login | valor |
|---|---|---|
| 1 | `ogrisel` | 1412 |
| 2 | `lesteve` | 1218 |
| 3 | `lorentzenchr` | 1058 |
| 4 | `jeremiedbb` | 898 |
| 5 | `betatim` | 686 |
| 6 | `cakedev0` | 600 |
| 7 | `StefanieSenger` | 502 |
| 8 | `AnneBeyer` | 388 |
| 9 | `lucyleeow` | 386 |
| 10 | `antoinebaker` | 226 |

## Volume × importância e efeito do peso

| Comparação | Valor |
|---|---|
| Spearman PageRank × volume (itens abertos) | 0.286 |
| Spearman PageRank × grau de entrada ponderado | 0.950 |
| Spearman PageRank com peso × sem peso | 0.987 |
| Top-10 em comum, com peso × sem peso | 9 de 10 |

## Comunidades (propagação de rótulos, 10 seeds)

Modularidade Q = 0.132 ± 0.075; melhor seed = 9 (Q = 0.346),
com 166 comunidades entre os vértices ativos.

| Comunidade | Tamanho | Membros de maior PageRank |
|---|---|---|
| 0 | 290 | `betatim`, `ogrisel`, `cakedev0`, `david-cortes-intel`, `itamarst` |
| 1 | 276 | `lesteve`, `DeaMariaLeon`, `AnneBeyer`, `scikit-learn-bot`, `StefanieSenger` |
| 2 | 200 | `lorentzenchr`, `amueller`, `thomasjpfan`, `auguste-probabl`, `lcrmorin` |
| 3 | 158 | `jeremiedbb`, `FrancoisPgm`, `mariam851`, `saimanoj14`, `mitalidaduria` |
| 4 | 14 | `regarmukesh3g`, `ammar-iitm`, `VedantMadane`, `matteodellamico`, `norbertryc` |

## Figura

![discussoes](figura.png)

A figura mostra só o núcleo: os 120 vértices ativos de maior grau ponderado total.
Tamanho = PageRank, cor = comunidade (cinza = comunidades fora das 9 maiores),
espessura da seta = peso (escala log). O grafo completo está em `grafo.gexf`.

# Resultados: Discussões (comentários, peso 2)


Gerado automaticamente por `python -m grafos.gerar_grafos`. A explicação conceitual deste
grafo está em [`../../discussoes.md`](../../discussoes.md) (ou em `grafos/discussoes.md`).

## Estatísticas

| Medida | Valor |
|---|---|
| Vértices (mapa global, todos os grafos) | 1597 |
| Vértices ativos (com pelo menos uma aresta aqui) | 1340 |
| Arestas | 2188 |
| Densidade E / (n(n-1)) | 0.000858 |
| Componentes fracamente conexos (inclui isolados) | 310 |
| Maior componente fraco | 1230 |
| Grau de entrada máximo | 52 |
| Grau de saída máximo | 214 |
| Peso total das arestas | 10290 |

## Quem mais RECEBE interações (PageRank no grafo original, 54 iterações)

| # | login | valor |
|---|---|---|
| 1 | `ogrisel` | 0.01734 |
| 2 | `betatim` | 0.01719 |
| 3 | `cakedev0` | 0.01672 |
| 4 | `david-cortes-intel` | 0.01562 |
| 5 | `lorentzenchr` | 0.01542 |
| 6 | `lesteve` | 0.01510 |
| 7 | `jeremiedbb` | 0.01120 |
| 8 | `DeaMariaLeon` | 0.01089 |
| 9 | `AnneBeyer` | 0.01058 |
| 10 | `itamarst` | 0.00721 |

## Quem mais AGE (PageRank no grafo transposto)

| # | login | valor |
|---|---|---|
| 1 | `ogrisel` | 0.08873 |
| 2 | `lorentzenchr` | 0.06925 |
| 3 | `lesteve` | 0.06009 |
| 4 | `jeremiedbb` | 0.05898 |
| 5 | `betatim` | 0.04441 |
| 6 | `cakedev0` | 0.03794 |
| 7 | `lucyleeow` | 0.03132 |
| 8 | `StefanieSenger` | 0.03107 |
| 9 | `AnneBeyer` | 0.02326 |
| 10 | `DeaMariaLeon` | 0.01547 |

## Grau ponderado

Entrada (soma dos pesos recebidos):

| # | login | valor |
|---|---|---|
| 1 | `cakedev0` | 580 |
| 2 | `lorentzenchr` | 564 |
| 3 | `ogrisel` | 488 |
| 4 | `betatim` | 394 |
| 5 | `DeaMariaLeon` | 374 |
| 6 | `lesteve` | 322 |
| 7 | `jeremiedbb` | 300 |
| 8 | `david-cortes-intel` | 298 |
| 9 | `AnneBeyer` | 284 |
| 10 | `itamarst` | 222 |

Saída (soma dos pesos emitidos):

| # | login | valor |
|---|---|---|
| 1 | `ogrisel` | 1266 |
| 2 | `lorentzenchr` | 1050 |
| 3 | `lesteve` | 972 |
| 4 | `jeremiedbb` | 874 |
| 5 | `betatim` | 658 |
| 6 | `cakedev0` | 578 |
| 7 | `StefanieSenger` | 460 |
| 8 | `lucyleeow` | 386 |
| 9 | `AnneBeyer` | 358 |
| 10 | `antoinebaker` | 226 |

## Volume × importância e efeito do peso

| Comparação | Valor |
|---|---|
| Spearman PageRank × volume (itens abertos) | 0.295 |
| Spearman PageRank × grau de entrada ponderado | 0.951 |
| Spearman PageRank com peso × sem peso | 0.988 |
| Top-10 em comum, com peso × sem peso | 10 de 10 |

## Comunidades (propagação de rótulos, 10 seeds)

Modularidade Q = 0.131 ± 0.062; melhor seed = 5 (Q = 0.305),
com 152 comunidades entre os vértices ativos.

| Comunidade | Tamanho | Membros de maior PageRank |
|---|---|---|
| 0 | 511 | `ogrisel`, `betatim`, `cakedev0`, `david-cortes-intel`, `lorentzenchr` |
| 1 | 440 | `lesteve`, `jeremiedbb`, `DeaMariaLeon`, `AnneBeyer`, `StefanieSenger` |
| 2 | 13 | `regarmukesh3g`, `ammar-iitm`, `VedantMadane`, `matteodellamico`, `norbertryc` |
| 3 | 7 | `mayer79`, `solegalli`, `lionelkusch`, `Shikhar-Kesharwani`, `VimalN2005` |
| 5 | 6 | `stephantul`, `harshahokrane`, `lfourniercm`, `Bindhumahanthi`, `Marwan-verse` |

## Figura

![discussoes](figura.png)

A figura mostra só o núcleo: os 120 vértices ativos de maior grau ponderado total.
Tamanho = PageRank, cor = comunidade (cinza = comunidades fora das 9 maiores),
espessura da seta = peso (escala log). O grafo completo está em `grafo.gexf`.

# Resumo comparativo dos quatro grafos


Fonte: `data/interactions.csv`. Usuários no mapa global: 1597.

## Estatísticas

| Grafo | V ativos | E | Densidade | Comp. fracos* | Maior comp. | Grau ent. máx | Grau saí. máx | Peso total | Q (média) |
|---|---|---|---|---|---|---|---|---|---|
| discussoes | 1340 | 2188 | 0.00086 | 310 | 1230 | 52 | 214 | 10290 | 0.131 |
| issues | 313 | 393 | 0.00015 | 1285 | 313 | 6 | 109 | 1410 | 0.571 |
| revisao | 396 | 858 | 0.00034 | 1213 | 369 | 24 | 119 | 20835 | 0.021 |
| consolidado | 1477 | 2671 | 0.00105 | 169 | 1375 | 54 | 263 | 32535 | 0.056 |

\* Conta os vértices isolados como componentes (o mapa de índices é o mesmo nos quatro grafos).

## Top-10 por PageRank (quem recebe interações relevantes)

| # | discussoes | issues | revisao | consolidado |
|---|---|---|---|---|
| 1 | `ogrisel` | `amueller` | `cakedev0` | `cakedev0` |
| 2 | `betatim` | `betatim` | `jeremiedbb` | `jeremiedbb` |
| 3 | `cakedev0` | `RoboDevelopX` | `lorentzenchr` | `lorentzenchr` |
| 4 | `david-cortes-intel` | `Remi-Gau` | `DeaMariaLeon` | `ogrisel` |
| 5 | `lorentzenchr` | `mathewOracle` | `ogrisel` | `betatim` |
| 6 | `lesteve` | `vashita-pandey` | `AnneBeyer` | `AnneBeyer` |
| 7 | `jeremiedbb` | `david-cortes-intel` | `FrancoisPgm` | `lesteve` |
| 8 | `DeaMariaLeon` | `jeremiedbb` | `lucyleeow` | `david-cortes-intel` |
| 9 | `AnneBeyer` | `ogrisel` | `lesteve` | `DeaMariaLeon` |
| 10 | `itamarst` | `lorentzenchr` | `StefanieSenger` | `FrancoisPgm` |

## Os grafos concordam? (PageRank: Spearman / nº do top-10 em comum)

| | discussoes | issues | revisao | consolidado |
|---|---|---|---|---|
| **discussoes** | 1.00 / 10 | 0.37 / 5 | 0.17 / 7 | 0.89 / 9 |
| **issues** | 0.37 / 5 | 1.00 / 10 | 0.02 / 3 | 0.40 / 5 |
| **revisao** | 0.17 / 7 | 0.02 / 3 | 1.00 / 10 | 0.46 / 8 |
| **consolidado** | 0.89 / 9 | 0.40 / 5 | 0.46 / 8 | 1.00 / 10 |

## Painel

![painel](painel.png)

Detalhes de cada grafo: [discussoes](discussoes/resultados.md), [issues](issues/resultados.md),
[revisao](revisao/resultados.md), [consolidado](consolidado/resultados.md).

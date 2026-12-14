# Resumo comparativo dos quatro grafos


Fonte: `data/interactions.csv`. Usuários no mapa global: 1601.

## Estatísticas

| Grafo | V ativos | E | Densidade | Comp. fracos* | Maior comp. | Grau ent. máx | Grau saí. máx | Peso total | Q (média) |
|---|---|---|---|---|---|---|---|---|---|
| discussoes | 1344 | 2205 | 0.00086 | 310 | 1234 | 52 | 215 | 10882 | 0.132 |
| issues | 314 | 401 | 0.00016 | 1288 | 314 | 8 | 110 | 1596 | 0.551 |
| revisao | 397 | 867 | 0.00034 | 1216 | 370 | 24 | 120 | 22446 | 0.058 |
| consolidado | 1481 | 2689 | 0.00105 | 169 | 1379 | 54 | 264 | 34924 | 0.053 |

\* Conta os vértices isolados como componentes (o mapa de índices é o mesmo nos quatro grafos).

## Top-10 por PageRank (quem recebe interações relevantes)

| # | discussoes | issues | revisao | consolidado |
|---|---|---|---|---|
| 1 | `betatim` | `scikit-learn-bot` | `cakedev0` | `cakedev0` |
| 2 | `ogrisel` | `amueller` | `jeremiedbb` | `ogrisel` |
| 3 | `cakedev0` | `betatim` | `lorentzenchr` | `lorentzenchr` |
| 4 | `david-cortes-intel` | `RoboDevelopX` | `ogrisel` | `jeremiedbb` |
| 5 | `lorentzenchr` | `mathewOracle` | `DeaMariaLeon` | `betatim` |
| 6 | `lesteve` | `Remi-Gau` | `AnneBeyer` | `lesteve` |
| 7 | `jeremiedbb` | `vashita-pandey` | `FrancoisPgm` | `AnneBeyer` |
| 8 | `DeaMariaLeon` | `jeremiedbb` | `scikit-learn-bot` | `david-cortes-intel` |
| 9 | `AnneBeyer` | `david-cortes-intel` | `lucyleeow` | `DeaMariaLeon` |
| 10 | `scikit-learn-bot` | `lorentzenchr` | `lesteve` | `scikit-learn-bot` |

## Os grafos concordam? (PageRank: Spearman / nº do top-10 em comum)

| | discussoes | issues | revisao | consolidado |
|---|---|---|---|---|
| **discussoes** | 1.00 / 10 | 0.38 / 5 | 0.17 / 8 | 0.89 / 10 |
| **issues** | 0.38 / 5 | 1.00 / 10 | 0.02 / 3 | 0.40 / 5 |
| **revisao** | 0.17 / 8 | 0.02 / 3 | 1.00 / 10 | 0.46 / 8 |
| **consolidado** | 0.89 / 10 | 0.40 / 5 | 0.46 / 8 | 1.00 / 10 |

## Painel

![painel](painel.png)

Detalhes de cada grafo: [discussoes](discussoes/resultados.md), [issues](issues/resultados.md),
[revisao](revisao/resultados.md), [consolidado](consolidado/resultados.md).

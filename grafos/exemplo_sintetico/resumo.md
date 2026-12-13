# Resumo comparativo dos quatro grafos

> **ATENÇÃO: DADOS SINTÉTICOS (FICTÍCIOS).** Gerados por `grafos/exemplo_sintetico.py` só para ilustrar o formato dos grafos. Não vêm do scikit-learn e **não podem ir para o relatório**.

Fonte: `grafos/exemplo_sintetico/interactions_sintetico.csv`. Usuários no mapa global: 157.

## Estatísticas

| Grafo | V ativos | E | Densidade | Comp. fracos* | Maior comp. | Grau ent. máx | Grau saí. máx | Peso total | Q (média) |
|---|---|---|---|---|---|---|---|---|---|
| discussoes | 157 | 1102 | 0.04499 | 1 | 157 | 28 | 51 | 2902 | 0.233 |
| issues | 109 | 157 | 0.00641 | 50 | 107 | 4 | 19 | 486 | 0.487 |
| revisao | 68 | 354 | 0.01445 | 90 | 68 | 10 | 37 | 4947 | 0.377 |
| consolidado | 157 | 1351 | 0.05516 | 1 | 157 | 30 | 70 | 8335 | 0.326 |

\* Conta os vértices isolados como componentes (o mapa de índices é o mesmo nos quatro grafos).

## Top-10 por PageRank (quem recebe interações relevantes)

| # | discussoes | issues | revisao | consolidado |
|---|---|---|---|---|
| 1 | `contrib_15` | `usuario_063` | `usuario_001` | `contrib_15` |
| 2 | `contrib_23` | `usuario_031` | `usuario_021` | `contrib_16` |
| 3 | `contrib_16` | `usuario_073` | `contrib_07` | `contrib_23` |
| 4 | `contrib_20` | `usuario_006` | `contrib_22` | `usuario_006` |
| 5 | `contrib_05` | `usuario_107` | `contrib_09` | `contrib_29` |
| 6 | `contrib_04` | `usuario_020` | `contrib_13` | `contrib_20` |
| 7 | `contrib_02` | `usuario_089` | `contrib_28` | `contrib_04` |
| 8 | `contrib_29` | `contrib_09` | `contrib_26` | `contrib_05` |
| 9 | `contrib_26` | `usuario_004` | `usuario_009` | `contrib_09` |
| 10 | `usuario_019` | `usuario_113` | `contrib_14` | `contrib_28` |

## Os grafos concordam? (PageRank: Spearman / nº do top-10 em comum)

| | discussoes | issues | revisao | consolidado |
|---|---|---|---|---|
| **discussoes** | 1.00 / 10 | 0.38 / 0 | 0.67 / 1 | 0.97 / 7 |
| **issues** | 0.38 / 0 | 1.00 / 10 | 0.06 / 1 | 0.38 / 2 |
| **revisao** | 0.67 / 1 | 0.06 / 1 | 1.00 / 10 | 0.76 / 2 |
| **consolidado** | 0.97 / 7 | 0.38 / 2 | 0.76 / 2 | 1.00 / 10 |

## Painel

![painel](painel.png)

Detalhes de cada grafo: [discussoes](discussoes/resultados.md), [issues](issues/resultados.md),
[revisao](revisao/resultados.md), [consolidado](consolidado/resultados.md).

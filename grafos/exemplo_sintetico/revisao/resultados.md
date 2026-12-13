# Resultados: Revisão e integração (review 4, merge 5)

> **ATENÇÃO: DADOS SINTÉTICOS (FICTÍCIOS).** Gerados por `grafos/exemplo_sintetico.py` só para ilustrar o formato dos grafos. Não vêm do scikit-learn e **não podem ir para o relatório**.

Gerado automaticamente por `python -m grafos.gerar_grafos`. A explicação conceitual deste
grafo está em [`../../revisao.md`](../../revisao.md) (ou em `grafos/revisao.md`).

## Estatísticas

| Medida | Valor |
|---|---|
| Vértices (mapa global, todos os grafos) | 157 |
| Vértices ativos (com pelo menos uma aresta aqui) | 68 |
| Arestas | 354 |
| Densidade E / (n(n-1)) | 0.014454 |
| Componentes fracamente conexos (inclui isolados) | 90 |
| Maior componente fraco | 68 |
| Grau de entrada máximo | 10 |
| Grau de saída máximo | 37 |
| Peso total das arestas | 4947 |

## Quem mais RECEBE interações (PageRank no grafo original, 12 iterações)

| # | login | valor |
|---|---|---|
| 1 | `usuario_001` | 0.02061 |
| 2 | `usuario_021` | 0.01680 |
| 3 | `contrib_07` | 0.01652 |
| 4 | `contrib_22` | 0.01604 |
| 5 | `contrib_09` | 0.01538 |
| 6 | `contrib_13` | 0.01524 |
| 7 | `contrib_28` | 0.01512 |
| 8 | `contrib_26` | 0.01446 |
| 9 | `usuario_009` | 0.01418 |
| 10 | `contrib_14` | 0.01260 |

## Quem mais AGE (PageRank no grafo transposto)

| # | login | valor |
|---|---|---|
| 1 | `mantenedor_01` | 0.18070 |
| 2 | `mantenedor_05` | 0.17467 |
| 3 | `mantenedor_03` | 0.09626 |
| 4 | `mantenedor_04` | 0.04420 |
| 5 | `mantenedor_08` | 0.04179 |
| 6 | `mantenedor_06` | 0.03560 |
| 7 | `mantenedor_02` | 0.03236 |
| 8 | `mantenedor_07` | 0.01787 |
| 9 | `contrib_09` | 0.01599 |
| 10 | `contrib_04` | 0.00521 |

## Grau ponderado

Entrada (soma dos pesos recebidos):

| # | login | valor |
|---|---|---|
| 1 | `contrib_07` | 195 |
| 2 | `contrib_16` | 195 |
| 3 | `contrib_15` | 194 |
| 4 | `contrib_29` | 182 |
| 5 | `contrib_13` | 150 |
| 6 | `contrib_06` | 142 |
| 7 | `contrib_02` | 140 |
| 8 | `contrib_20` | 135 |
| 9 | `contrib_23` | 135 |
| 10 | `contrib_27` | 134 |

Saída (soma dos pesos emitidos):

| # | login | valor |
|---|---|---|
| 1 | `mantenedor_08` | 671 |
| 2 | `mantenedor_06` | 589 |
| 3 | `mantenedor_03` | 580 |
| 4 | `mantenedor_04` | 556 |
| 5 | `mantenedor_02` | 545 |
| 6 | `mantenedor_05` | 536 |
| 7 | `mantenedor_01` | 500 |
| 8 | `mantenedor_07` | 450 |
| 9 | `contrib_19` | 48 |
| 10 | `contrib_28` | 40 |

## Volume × importância e efeito do peso

| Comparação | Valor |
|---|---|
| Spearman PageRank × volume (itens abertos) | 0.751 |
| Spearman PageRank × grau de entrada ponderado | 0.971 |
| Spearman PageRank com peso × sem peso | 0.998 |
| Top-10 em comum, com peso × sem peso | 7 de 10 |

## Comunidades (propagação de rótulos, 10 seeds)

Modularidade Q = 0.377 ± 0.001; melhor seed = 1 (Q = 0.377),
com 2 comunidades entre os vértices ativos.

| Comunidade | Tamanho | Membros de maior PageRank |
|---|---|---|
| 0 | 37 | `usuario_001`, `usuario_021`, `contrib_22`, `contrib_28`, `contrib_26` |
| 1 | 31 | `contrib_07`, `contrib_09`, `contrib_13`, `usuario_014`, `contrib_29` |

## Figura

![revisao](figura.png)

A figura mostra só o núcleo: os 68 vértices ativos de maior grau ponderado total.
Tamanho = PageRank, cor = comunidade (cinza = comunidades fora das 9 maiores),
espessura da seta = peso (escala log). O grafo completo está em `grafo.gexf`.

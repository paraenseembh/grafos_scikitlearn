# Resultados: Consolidado (soma de todas as interações)

> **ATENÇÃO: DADOS SINTÉTICOS (FICTÍCIOS).** Gerados por `grafos/exemplo_sintetico.py` só para ilustrar o formato dos grafos. Não vêm do scikit-learn e **não podem ir para o relatório**.

Gerado automaticamente por `python -m grafos.gerar_grafos`. A explicação conceitual deste
grafo está em [`../../consolidado.md`](../../consolidado.md) (ou em `grafos/consolidado.md`).

## Estatísticas

| Medida | Valor |
|---|---|
| Vértices (mapa global, todos os grafos) | 157 |
| Vértices ativos (com pelo menos uma aresta aqui) | 157 |
| Arestas | 1351 |
| Densidade E / (n(n-1)) | 0.055161 |
| Componentes fracamente conexos (inclui isolados) | 1 |
| Maior componente fraco | 157 |
| Grau de entrada máximo | 30 |
| Grau de saída máximo | 70 |
| Peso total das arestas | 8335 |

## Quem mais RECEBE interações (PageRank no grafo original, 14 iterações)

| # | login | valor |
|---|---|---|
| 1 | `contrib_15` | 0.03215 |
| 2 | `contrib_16` | 0.02564 |
| 3 | `contrib_23` | 0.02313 |
| 4 | `usuario_006` | 0.02114 |
| 5 | `contrib_29` | 0.02090 |
| 6 | `contrib_20` | 0.01963 |
| 7 | `contrib_04` | 0.01905 |
| 8 | `contrib_05` | 0.01867 |
| 9 | `contrib_09` | 0.01819 |
| 10 | `contrib_28` | 0.01712 |

## Quem mais AGE (PageRank no grafo transposto)

| # | login | valor |
|---|---|---|
| 1 | `mantenedor_01` | 0.11200 |
| 2 | `mantenedor_03` | 0.08468 |
| 3 | `mantenedor_05` | 0.08008 |
| 4 | `mantenedor_08` | 0.07706 |
| 5 | `mantenedor_07` | 0.06051 |
| 6 | `mantenedor_02` | 0.05732 |
| 7 | `mantenedor_04` | 0.05379 |
| 8 | `mantenedor_06` | 0.05082 |
| 9 | `contrib_09` | 0.02382 |
| 10 | `contrib_03` | 0.02227 |

## Grau ponderado

Entrada (soma dos pesos recebidos):

| # | login | valor |
|---|---|---|
| 1 | `contrib_15` | 292 |
| 2 | `contrib_16` | 287 |
| 3 | `contrib_29` | 250 |
| 4 | `contrib_20` | 247 |
| 5 | `contrib_07` | 231 |
| 6 | `contrib_06` | 218 |
| 7 | `contrib_23` | 209 |
| 8 | `contrib_19` | 192 |
| 9 | `contrib_02` | 190 |
| 10 | `contrib_05` | 190 |

Saída (soma dos pesos emitidos):

| # | login | valor |
|---|---|---|
| 1 | `mantenedor_08` | 903 |
| 2 | `mantenedor_06` | 806 |
| 3 | `mantenedor_02` | 770 |
| 4 | `mantenedor_03` | 753 |
| 5 | `mantenedor_05` | 738 |
| 6 | `mantenedor_04` | 735 |
| 7 | `mantenedor_01` | 678 |
| 8 | `mantenedor_07` | 671 |
| 9 | `contrib_10` | 92 |
| 10 | `contrib_14` | 89 |

## Volume × importância e efeito do peso

| Comparação | Valor |
|---|---|
| Spearman PageRank × volume (itens abertos) | 0.869 |
| Spearman PageRank × grau de entrada ponderado | 0.905 |
| Spearman PageRank com peso × sem peso | 0.986 |
| Top-10 em comum, com peso × sem peso | 8 de 10 |

## Comunidades (propagação de rótulos, 10 seeds)

Modularidade Q = 0.326 ± 0.001; melhor seed = 2 (Q = 0.327),
com 2 comunidades entre os vértices ativos.

| Comunidade | Tamanho | Membros de maior PageRank |
|---|---|---|
| 0 | 85 | `contrib_15`, `contrib_23`, `contrib_29`, `contrib_05`, `contrib_09` |
| 1 | 72 | `contrib_16`, `usuario_006`, `contrib_20`, `contrib_04`, `contrib_28` |

## Figura

![consolidado](figura.png)

A figura mostra só o núcleo: os 120 vértices ativos de maior grau ponderado total.
Tamanho = PageRank, cor = comunidade (cinza = comunidades fora das 9 maiores),
espessura da seta = peso (escala log). O grafo completo está em `grafo.gexf`.

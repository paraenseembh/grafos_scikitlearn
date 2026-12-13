# Resultados: Discussões (comentários, peso 2)

> **ATENÇÃO: DADOS SINTÉTICOS (FICTÍCIOS).** Gerados por `grafos/exemplo_sintetico.py` só para ilustrar o formato dos grafos. Não vêm do scikit-learn e **não podem ir para o relatório**.

Gerado automaticamente por `python -m grafos.gerar_grafos`. A explicação conceitual deste
grafo está em [`../../discussoes.md`](../../discussoes.md) (ou em `grafos/discussoes.md`).

## Estatísticas

| Medida | Valor |
|---|---|
| Vértices (mapa global, todos os grafos) | 157 |
| Vértices ativos (com pelo menos uma aresta aqui) | 157 |
| Arestas | 1102 |
| Densidade E / (n(n-1)) | 0.044994 |
| Componentes fracamente conexos (inclui isolados) | 1 |
| Maior componente fraco | 157 |
| Grau de entrada máximo | 28 |
| Grau de saída máximo | 51 |
| Peso total das arestas | 2902 |

## Quem mais RECEBE interações (PageRank no grafo original, 14 iterações)

| # | login | valor |
|---|---|---|
| 1 | `contrib_15` | 0.03156 |
| 2 | `contrib_23` | 0.02506 |
| 3 | `contrib_16` | 0.02355 |
| 4 | `contrib_20` | 0.02211 |
| 5 | `contrib_05` | 0.02036 |
| 6 | `contrib_04` | 0.01964 |
| 7 | `contrib_02` | 0.01922 |
| 8 | `contrib_29` | 0.01843 |
| 9 | `contrib_26` | 0.01686 |
| 10 | `usuario_019` | 0.01568 |

## Quem mais AGE (PageRank no grafo transposto)

| # | login | valor |
|---|---|---|
| 1 | `mantenedor_07` | 0.06257 |
| 2 | `mantenedor_03` | 0.04773 |
| 3 | `mantenedor_06` | 0.03956 |
| 4 | `mantenedor_04` | 0.03914 |
| 5 | `mantenedor_05` | 0.03808 |
| 6 | `mantenedor_02` | 0.03541 |
| 7 | `usuario_028` | 0.03511 |
| 8 | `mantenedor_01` | 0.03326 |
| 9 | `mantenedor_08` | 0.03013 |
| 10 | `contrib_08` | 0.02604 |

## Grau ponderado

Entrada (soma dos pesos recebidos):

| # | login | valor |
|---|---|---|
| 1 | `contrib_20` | 106 |
| 2 | `contrib_15` | 92 |
| 3 | `contrib_16` | 86 |
| 4 | `contrib_04` | 78 |
| 5 | `contrib_23` | 74 |
| 6 | `contrib_06` | 70 |
| 7 | `contrib_19` | 64 |
| 8 | `contrib_05` | 62 |
| 9 | `contrib_08` | 62 |
| 10 | `contrib_29` | 62 |

Saída (soma dos pesos emitidos):

| # | login | valor |
|---|---|---|
| 1 | `mantenedor_07` | 182 |
| 2 | `mantenedor_02` | 174 |
| 3 | `mantenedor_06` | 172 |
| 4 | `mantenedor_08` | 172 |
| 5 | `mantenedor_05` | 148 |
| 6 | `mantenedor_01` | 136 |
| 7 | `mantenedor_03` | 134 |
| 8 | `mantenedor_04` | 128 |
| 9 | `contrib_14` | 54 |
| 10 | `contrib_10` | 50 |

## Volume × importância e efeito do peso

| Comparação | Valor |
|---|---|
| Spearman PageRank × volume (itens abertos) | 0.852 |
| Spearman PageRank × grau de entrada ponderado | 0.912 |
| Spearman PageRank com peso × sem peso | 0.995 |
| Top-10 em comum, com peso × sem peso | 9 de 10 |

## Comunidades (propagação de rótulos, 10 seeds)

Modularidade Q = 0.233 ± 0.084; melhor seed = 0 (Q = 0.272),
com 2 comunidades entre os vértices ativos.

| Comunidade | Tamanho | Membros de maior PageRank |
|---|---|---|
| 0 | 82 | `contrib_15`, `contrib_23`, `contrib_05`, `contrib_29`, `usuario_099` |
| 1 | 75 | `contrib_16`, `contrib_20`, `contrib_04`, `contrib_02`, `contrib_26` |

## Figura

![discussoes](figura.png)

A figura mostra só o núcleo: os 120 vértices ativos de maior grau ponderado total.
Tamanho = PageRank, cor = comunidade (cinza = comunidades fora das 9 maiores),
espessura da seta = peso (escala log). O grafo completo está em `grafo.gexf`.

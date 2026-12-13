# Resultados: Gerenciamento de issues (fechamento, peso 3)

> **ATENÇÃO: DADOS SINTÉTICOS (FICTÍCIOS).** Gerados por `grafos/exemplo_sintetico.py` só para ilustrar o formato dos grafos. Não vêm do scikit-learn e **não podem ir para o relatório**.

Gerado automaticamente por `python -m grafos.gerar_grafos`. A explicação conceitual deste
grafo está em [`../../issues.md`](../../issues.md) (ou em `grafos/issues.md`).

## Estatísticas

| Medida | Valor |
|---|---|
| Vértices (mapa global, todos os grafos) | 157 |
| Vértices ativos (com pelo menos uma aresta aqui) | 109 |
| Arestas | 157 |
| Densidade E / (n(n-1)) | 0.006410 |
| Componentes fracamente conexos (inclui isolados) | 50 |
| Maior componente fraco | 107 |
| Grau de entrada máximo | 4 |
| Grau de saída máximo | 19 |
| Peso total das arestas | 486 |

## Quem mais RECEBE interações (PageRank no grafo original, 8 iterações)

| # | login | valor |
|---|---|---|
| 1 | `usuario_063` | 0.01489 |
| 2 | `usuario_031` | 0.01414 |
| 3 | `usuario_073` | 0.01261 |
| 4 | `usuario_006` | 0.01233 |
| 5 | `usuario_107` | 0.01061 |
| 6 | `usuario_020` | 0.01059 |
| 7 | `usuario_089` | 0.01055 |
| 8 | `contrib_09` | 0.01032 |
| 9 | `usuario_004` | 0.01028 |
| 10 | `usuario_113` | 0.01024 |

## Quem mais AGE (PageRank no grafo transposto)

| # | login | valor |
|---|---|---|
| 1 | `mantenedor_08` | 0.10829 |
| 2 | `mantenedor_02` | 0.06074 |
| 3 | `mantenedor_04` | 0.05452 |
| 4 | `mantenedor_03` | 0.04477 |
| 5 | `mantenedor_07` | 0.04130 |
| 6 | `mantenedor_05` | 0.03885 |
| 7 | `mantenedor_06` | 0.03308 |
| 8 | `contrib_24` | 0.03195 |
| 9 | `mantenedor_01` | 0.02678 |
| 10 | `contrib_03` | 0.01331 |

## Grau ponderado

Entrada (soma dos pesos recebidos):

| # | login | valor |
|---|---|---|
| 1 | `usuario_020` | 12 |
| 2 | `usuario_093` | 12 |
| 3 | `usuario_109` | 12 |
| 4 | `contrib_08` | 9 |
| 5 | `contrib_24` | 9 |
| 6 | `usuario_002` | 9 |
| 7 | `usuario_006` | 9 |
| 8 | `usuario_033` | 9 |
| 9 | `usuario_055` | 9 |
| 10 | `usuario_063` | 9 |

Saída (soma dos pesos emitidos):

| # | login | valor |
|---|---|---|
| 1 | `mantenedor_08` | 60 |
| 2 | `mantenedor_05` | 54 |
| 3 | `mantenedor_02` | 51 |
| 4 | `mantenedor_04` | 51 |
| 5 | `mantenedor_06` | 45 |
| 6 | `mantenedor_01` | 42 |
| 7 | `mantenedor_03` | 39 |
| 8 | `mantenedor_07` | 39 |
| 9 | `contrib_29` | 9 |
| 10 | `contrib_01` | 6 |

## Volume × importância e efeito do peso

| Comparação | Valor |
|---|---|
| Spearman PageRank × volume (itens abertos) | 0.409 |
| Spearman PageRank × grau de entrada ponderado | 0.896 |
| Spearman PageRank com peso × sem peso | 0.995 |
| Top-10 em comum, com peso × sem peso | 10 de 10 |

## Comunidades (propagação de rótulos, 10 seeds)

Modularidade Q = 0.487 ± 0.008; melhor seed = 7 (Q = 0.497),
com 22 comunidades entre os vértices ativos.

| Comunidade | Tamanho | Membros de maior PageRank |
|---|---|---|
| 0 | 15 | `usuario_077`, `contrib_24`, `usuario_065`, `usuario_106`, `usuario_044` |
| 1 | 13 | `usuario_063`, `usuario_055`, `usuario_008`, `mantenedor_05`, `usuario_080` |
| 2 | 9 | `usuario_028`, `usuario_103`, `usuario_012`, `usuario_003`, `usuario_013` |
| 3 | 9 | `usuario_102`, `usuario_112`, `usuario_009`, `mantenedor_06`, `usuario_014` |
| 4 | 8 | `usuario_006`, `mantenedor_02`, `usuario_109`, `usuario_099`, `contrib_06` |

## Figura

![issues](figura.png)

A figura mostra só o núcleo: os 109 vértices ativos de maior grau ponderado total.
Tamanho = PageRank, cor = comunidade (cinza = comunidades fora das 9 maiores),
espessura da seta = peso (escala log). O grafo completo está em `grafo.gexf`.

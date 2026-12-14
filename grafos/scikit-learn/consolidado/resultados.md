# Resultados: Consolidado (soma de todas as interações)


Gerado automaticamente por `python -m grafos.gerar_grafos`. A explicação conceitual deste
grafo está em [`../../consolidado.md`](../../consolidado.md) (ou em `grafos/consolidado.md`).

## Estatísticas

| Medida | Valor |
|---|---|
| Vértices (mapa global, todos os grafos) | 1597 |
| Vértices ativos (com pelo menos uma aresta aqui) | 1477 |
| Arestas | 2671 |
| Densidade E / (n(n-1)) | 0.001048 |
| Componentes fracamente conexos (inclui isolados) | 169 |
| Maior componente fraco | 1375 |
| Grau de entrada máximo | 54 |
| Grau de saída máximo | 263 |
| Peso total das arestas | 32535 |

## Quem mais RECEBE interações (PageRank no grafo original, 55 iterações)

| # | login | valor |
|---|---|---|
| 1 | `cakedev0` | 0.02250 |
| 2 | `jeremiedbb` | 0.01905 |
| 3 | `lorentzenchr` | 0.01858 |
| 4 | `ogrisel` | 0.01826 |
| 5 | `betatim` | 0.01653 |
| 6 | `AnneBeyer` | 0.01574 |
| 7 | `lesteve` | 0.01562 |
| 8 | `david-cortes-intel` | 0.01403 |
| 9 | `DeaMariaLeon` | 0.01379 |
| 10 | `FrancoisPgm` | 0.00992 |

## Quem mais AGE (PageRank no grafo transposto)

| # | login | valor |
|---|---|---|
| 1 | `ogrisel` | 0.10624 |
| 2 | `lorentzenchr` | 0.08523 |
| 3 | `jeremiedbb` | 0.06971 |
| 4 | `lesteve` | 0.05668 |
| 5 | `betatim` | 0.04782 |
| 6 | `virchan` | 0.04388 |
| 7 | `OmarManzoor` | 0.04049 |
| 8 | `StefanieSenger` | 0.03888 |
| 9 | `lucyleeow` | 0.03668 |
| 10 | `cakedev0` | 0.03507 |

## Grau ponderado

Entrada (soma dos pesos recebidos):

| # | login | valor |
|---|---|---|
| 1 | `lorentzenchr` | 2776 |
| 2 | `cakedev0` | 2173 |
| 3 | `FrancoisPgm` | 1745 |
| 4 | `jeremiedbb` | 1704 |
| 5 | `AnneBeyer` | 1595 |
| 6 | `DeaMariaLeon` | 1361 |
| 7 | `ogrisel` | 1355 |
| 8 | `lucyleeow` | 1236 |
| 9 | `StefanieSenger` | 1084 |
| 10 | `lesteve` | 978 |

Saída (soma dos pesos emitidos):

| # | login | valor |
|---|---|---|
| 1 | `ogrisel` | 4672 |
| 2 | `jeremiedbb` | 4057 |
| 3 | `lorentzenchr` | 3113 |
| 4 | `lesteve` | 2695 |
| 5 | `betatim` | 1794 |
| 6 | `StefanieSenger` | 1709 |
| 7 | `virchan` | 1695 |
| 8 | `cakedev0` | 1541 |
| 9 | `OmarManzoor` | 1459 |
| 10 | `lucyleeow` | 1311 |

## Volume × importância e efeito do peso

| Comparação | Valor |
|---|---|
| Spearman PageRank × volume (itens abertos) | 0.357 |
| Spearman PageRank × grau de entrada ponderado | 0.891 |
| Spearman PageRank com peso × sem peso | 0.969 |
| Top-10 em comum, com peso × sem peso | 9 de 10 |

## Comunidades (propagação de rótulos, 10 seeds)

Modularidade Q = 0.056 ± 0.062; melhor seed = 6 (Q = 0.232),
com 116 comunidades entre os vértices ativos.

| Comunidade | Tamanho | Membros de maior PageRank |
|---|---|---|
| 0 | 700 | `cakedev0`, `lorentzenchr`, `ogrisel`, `betatim`, `lesteve` |
| 1 | 487 | `jeremiedbb`, `AnneBeyer`, `DeaMariaLeon`, `FrancoisPgm`, `StefanieSenger` |
| 2 | 8 | `MiniX16`, `dubekeshav`, `CodingSelim`, `Kayvan-Zahiri`, `VirajMishra1` |
| 3 | 7 | `Micky774`, `jarilappalainen`, `lorenzMuller`, `RayenAbde`, `louisdeleuil` |
| 4 | 5 | `KulikDM`, `AlwaysTwilight`, `NandiniDhanrale`, `deepith-18`, `mohsinm-dev` |

## Figura

![consolidado](figura.png)

A figura mostra só o núcleo: os 120 vértices ativos de maior grau ponderado total.
Tamanho = PageRank, cor = comunidade (cinza = comunidades fora das 9 maiores),
espessura da seta = peso (escala log). O grafo completo está em `grafo.gexf`.

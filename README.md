# TP Grafos: biblioteca própria + rede de colaboração do scikit-learn

Trabalho prático de **Teoria de Grafos e Computabilidade**, PUC Minas, 2026/2 (Prof. Gabriel Fonseca).
Grupo: Lucas, Sara Alves e Beatriz Santos.

> A biblioteca, os testes, o pipeline e os dois algoritmos estão implementados e testados, e a coleta real do
> `scikit-learn/scikit-learn` (dez/2025 a nov/2026) já foi feita: resultados em `grafos/scikit-learn/`.
> Os dados em `tests/fixtures/` e `grafos/exemplo_sintetico/` são **fictícios** e não devem aparecer no relatório.

## Estrutura

```
grafolib/            Etapa 1: biblioteca de grafos (sem NetworkX & cia.)
  abstract_graph.py    AbstractGraph: tudo o que independe da representação
  matrix_graph.py      AdjacencyMatrixGraph
  list_graph.py        AdjacencyListGraph
  gephi.py             exportação GEXF 1.3
  exceptions.py
demo/demo_etapa1.py  demonstração de todas as operações (roteiro da apresentação)
collector/           Etapa 2: baixa JSON bruto da API do GitHub -> data/raw/
parser/              data/raw -> data/interactions.csv  (offline, testável)
builder/             interactions.csv -> 4 grafos da grafolib
algorithms/          PageRank ponderado, propagação de rótulos, modularidade, estatísticas
grafos/              os 4 grafos de relações entre usuários: explicações + gerador (GEXF, PNG, resultados)
video/               vídeo-resumo do projeto (resumo_projeto.mp4), gerador e roteiro de narração
app.py               menu em terminal da Etapa 2
tests/               pytest (Etapa 1 e Etapa 2)
relatorio/           relatório LaTeX (modelo SBC)
```

> O pacote se chama `grafolib` e não `graphlib` porque `graphlib` já é um módulo da biblioteca padrão do Python (3.9+), e o nome repetido causaria conflito de importação.

## Instalação

```bash
python -m venv .venv && source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

## Execução

Testes:

```bash
python -m pytest -q
```

Demo da Etapa 1:

```bash
python -m demo.demo_etapa1
```

Reprodução da Etapa 2, passo a passo:

```bash
export GITHUB_TOKEN=seu_token_aqui   # nunca commitar o token
```

```bash
python -m collector.github_collector --since 2025-12-01 --until 2026-11-30
```

```bash
python -m parser.parse_raw
```

```bash
python app.py --report
```

Grafos, figuras e explicações (pasta [`grafos/`](grafos/README.md)):

```bash
python -m grafos.gerar_grafos
```

Figuras do relatório com o Gephi Toolkit (Gephi sem interface; requer Java 11+ e, em Linux sem tela, `xvfb-run`):

```bash
bash grafos/gephi/gerar_figuras.sh
```

Para o menu interativo, rode `python app.py`. Os arquivos `.gexf`, `resultados.json` e `estatisticas.csv` são gravados em `output/`.

Sugestão: antes do período completo, faça uma coleta de 1 mês (`--since 2026-11-01 --until 2026-11-30 --raw data/raw_teste`) para medir tempo e volume. O coletor é retomável: se cair, rode o mesmo comando de novo.

## Decisões de projeto (Etapa 1)

| Ponto | Decisão | Por quê |
|---|---|---|
| Peso inicial de vértice | `0.0` | neutro para somas |
| Peso inicial de aresta | `1.0` | aresta sem peso explícito conta como uma interação |
| `addEdge` repetido | idempotente (não altera contador nem peso) | o grafo é simples, não pode haver aresta múltipla |
| `addEdge(u,u)` | `SelfLoopError` | laços são proibidos |
| Vértice fora de `[0,n)` ou não inteiro | `InvalidVertexError` | operação inconsistente |
| `removeEdge` / `get`/`setEdgeWeight` em aresta inexistente | `EdgeNotFoundError` | exigido pelo enunciado |
| `isDivergent`/`isConvergent`/`isIncident` com aresta inexistente | `EdgeNotFoundError` | mesmo critério de "operação inconsistente" |
| Mesma aresta passada duas vezes em divergência/convergência | `False` | não são duas arestas distintas |
| `isConnected` | conectividade **fraca**; `n = 0` e `n = 1` → `True` | BFS ignorando a direção; casos triviais vacuamente conexos |
| `isCompleteGraph` | `E == n(n-1)`; `n ≤ 1` → `True` | vale porque o grafo é simples |
| Peso NaN/∞/não numérico | `InvalidWeightError` | evita propagar valores inválidos para os algoritmos |
| Matriz: ausência de aresta | `None` (e não `0`) | peso 0 é um peso válido |
| Lista: `succ` **e** `pred` | dobro de memória | predecessores e grau de entrada em O(1), essenciais para PageRank e BFS |
| `isSuccessor(u,v)` e `isPredecessor(u,v)` | ambos verdadeiros quando existe a aresta `(u, v)` | definição da seção 2.4 do enunciado: "v é sucessor de u" e "u é predecessor de v" |
| Extensões da API | `getSuccessors`, `getPredecessors`, `getEdges`, `set/getVertexLabel` | sem elas, PageRank ficaria O(n²) por vértice; o rótulo é o login no Gephi |

Complexidades:

| Operação | Matriz | Lista |
|---|---|---|
| `hasEdge`, `addEdge`, `removeEdge`, pesos | O(1) | O(1) esperado |
| Graus | O(1) (vetores mantidos) | O(1) |
| Sucessores / predecessores | O(n) | O(grau) |
| Memória | O(n²) | O(n + m) |

Na Etapa 2 usamos a **lista** para os grafos reais (milhares de usuários: uma matriz de 4.000 × 4.000 em Python passa de 128 MB). A matriz é usada nos testes de equivalência e pode ser usada em subgrafos pequenos (`build(rows, AdjacencyMatrixGraph)`).

## Decisões de modelagem (Etapa 2)

Aresta `u → v` significa que **u age em direção a v**.

| Grafo | Evento | Aresta | Peso |
|---|---|---|---|
| Discussões | `u` comenta issue/PR aberta por `v` | `u → v` | 2 |
| Issues | `u` fecha issue aberta por `v` | `u → v` | 3 |
| Revisão | `u` submete review no PR de `v` (qualquer state) | `u → v` | 4 |
| Revisão | `u` faz merge do PR de `v` | `u → v` | 5 |
| Consolidado | soma dos anteriores no mesmo par ordenado | `u → v` | Σ |

- **Aprovação é review**: cada submissão conta 4 uma única vez. Reviews `PENDING` são ignoradas.
- **Comentários inline de revisão** não são coletados: pertencem a uma review já contada (evita contagem dupla).
- **Abertura de issue/PR** não tem alvo, então vira **peso do vértice** (volume de atividade).
- **Alvo** de qualquer evento = autor do item (não os comentaristas anteriores).
- **Descartados** (contados em `data/parse_report.json`): autointerações, bots (`type == "Bot"`, login `*[bot]` ou lista `EXTRA_BOTS`, que hoje contém `scikit-learn-bot`), contas excluídas (`user` nulo ou `ghost`), eventos fora do período e duplicatas (`event_id`).
- **Período** filtrado pela data do evento, não pelo `updated_at` do item.
- **Índices**: um mapa global `login → índice` (ordem alfabética), igual nos quatro grafos.

## Algoritmos escolhidos

1. **PageRank ponderado** (Page et al., 1999): `d = 0,85`, tratamento de vértices sem saída, parada com norma L1 < 1e-6. Rodado também **sem pesos** e no **grafo transposto** (o original destaca quem *recebe* atenção; o transposto destaca quem *age*).
2. **Propagação de rótulos** (Raghavan, Albert e Kumara, 2007): grafo tratado como não direcionado (`A_ij = w(i,j) + w(j,i)`), 10 seeds; a partição é avaliada pela **modularidade Q** (Newman e Girvan, 2004), também implementada pelo grupo.

Os dois foram validados contra valores calculados à mão (ciclo, estrela, dois triângulos ligados por uma ponte) em `tests/test_etapa2.py`.

## Uso de IA

Ver [`AI_LOG.md`](AI_LOG.md).

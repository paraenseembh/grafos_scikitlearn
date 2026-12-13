# Grafos de relações entre usuários do scikit-learn

Esta pasta reúne os **quatro grafos principais** da Etapa 2, as explicações de cada um e o
script que os gera com a **nossa biblioteca** (`grafolib`) e os **nossos algoritmos**
(PageRank ponderado e propagação de rótulos). Nenhuma biblioteca de grafos externa é usada;
o `matplotlib` só desenha as figuras.

| Arquivo | Grafo | Pergunta que ele responde |
|---|---|---|
| [`discussoes.md`](discussoes.md) | Discussões (comentários) | Quem conversa com quem? Quem atrai debate? |
| [`issues.md`](issues.md) | Gerenciamento de issues (fechamento) | Quem faz a triagem, e de quem são as issues resolvidas? |
| [`revisao.md`](revisao.md) | Revisão e integração (review + merge) | Quem controla o que entra no código? |
| [`consolidado.md`](consolidado.md) | Consolidado (soma de tudo) | Visão geral da colaboração, e o que a soma esconde |

## Estado atual: o que é real e o que é ilustração

| Pasta | Conteúdo | Pode ir para o relatório? |
|---|---|---|
| `exemplo_sintetico/` | grafos gerados a partir de dados **inventados** (`mantenedor_01`, `contrib_07`, `usuario_042`...) por `exemplo_sintetico.py` | **Não.** Só mostra o formato dos grafos e testa o pipeline |
| `scikit-learn/` | grafos dos **dados reais** | Sim. A pasta é criada quando vocês rodarem a coleta (passo a passo abaixo) |

> A coleta real ainda não foi feita: o ambiente em que estes arquivos foram gerados não tinha
> acesso à API do GitHub para o repositório `scikit-learn/scikit-learn`. Com um token pessoal,
> os comandos abaixo geram tudo em `grafos/scikit-learn/` no mesmo formato do exemplo.

## Como gerar com os dados reais

Na raiz do repositório:

```bash
pip install -r requirements.txt
```

```bash
export GITHUB_TOKEN=seu_token_aqui
```

```bash
python -m collector.github_collector --since 2025-12-01 --until 2026-11-30
```

```bash
python -m parser.parse_raw
```

```bash
python -m grafos.gerar_grafos
```

Para refazer o exemplo sintético:

```bash
python -m grafos.gerar_grafos --exemplo
```

Para cada grafo, o script cria `<saida>/<grafo>/` com:

| Arquivo | O que é |
|---|---|
| `grafo.gexf` | grafo completo para o Gephi. Rótulo = login; atributos: `vertex_weight` (itens abertos), `pagerank`, `pagerank_transposto`, `comunidade`, `grau_entrada_pond`, `grau_saida_pond` |
| `arestas.csv` | lista de arestas `origem, destino, peso`, ordenada pelo peso |
| `figura.png` | prévia do desenho: só o **núcleo** (os 120 vértices de maior grau ponderado; mude com `--nucleo`) |
| `resultados.md` | estatísticas, top-10 (recebe / age / graus), Spearman e comunidades |

Na pasta de saída também ficam `resumo.md` (comparação entre os quatro grafos), `painel.png`
(os quatro lado a lado) e `estatisticas.json`.

## Convenções comuns aos quatro grafos

**Direção.** A aresta `u → v` significa *"u agiu em direção a v"*: `u` comentou, fechou,
revisou ou fez merge de algo que **`v` abriu**. O alvo é sempre o autor do item.

**Pesos.** Refletem o quanto a ação compromete quem age com o trabalho do outro:

| Interação | Peso | Grafo |
|---|---|---|
| comentário | 2 | discussões |
| fechamento de issue | 3 | issues |
| review (aprovação, pedido de mudança ou comentário de review) | 4 | revisão |
| merge | 5 | revisão |

Se o mesmo par interage várias vezes, os pesos **somam** (a aresta é única porque o grafo é
simples). Exemplo: `ana` deu duas reviews e um merge no PR de `beto`: aresta `ana → beto`
com peso 4 + 4 + 5 = 13.

**Vértices.** Um único mapa `login → índice` (ordem alfabética) é usado nos quatro grafos,
então o vértice 17 é a mesma pessoa em todos. Por isso cada grafo tem vértices **isolados**
(gente que só aparece nos outros grafos), e a estatística "vértices ativos" conta só quem tem
aresta naquele grafo.

**Peso do vértice.** Número de issues e PRs que a pessoa **abriu** no período. Abrir não tem
alvo, então não vira aresta; vira uma medida de **volume** de atividade, que comparamos com a
**importância estrutural** (PageRank).

**Descartes** (contados em `data/parse_report.json`): autointerações (laços são proibidos),
bots (`type == "Bot"` ou login `*[bot]`), contas excluídas (`ghost` ou usuário nulo),
eventos fora do período e eventos duplicados. Comentários inline de revisão não entram:
pertencem a uma review já contada.

## Como ler as medidas (vale para todos os grafos)

| Medida | Leitura com a nossa direção de aresta |
|---|---|
| grau de entrada (ponderado) | quanta atenção a pessoa **recebe** nos itens que abriu |
| grau de saída (ponderado) | quanto a pessoa **age** nos itens dos outros |
| PageRank (grafo original) | recebe atenção **de quem também recebe atenção**: importância como autor |
| PageRank (grafo transposto) | age sobre quem é importante: importância como revisor/mantenedor |
| comunidade | grupo que interage mais entre si do que com o resto (direção ignorada) |
| modularidade Q | qualidade da divisão em comunidades; acima de ~0,3 já indica estrutura clara |

## Exemplo pequeno (usado nas quatro explicações)

Quatro pessoas e quatro itens. Índices: `ana` = 0, `beto` = 1, `caio` = 2, `duda` = 3.

| Item | Autor | O que aconteceu |
|---|---|---|
| PR #10 | beto | ana comenta; caio comenta; ana aprova (review); caio pede mudanças (review) e depois aprova (review); ana faz merge |
| Issue #11 | duda | beto comenta; ana comenta; ana fecha |
| Issue #12 | beto | beto comenta (**descartado**: autointeração); caio fecha |
| PR #13 | caio | ana revisa; ana faz merge; duda comenta |

Peso dos vértices (itens abertos): ana 0, beto 2, caio 1, duda 1.
Cada arquivo de explicação mostra qual parte desse exemplo vira aresta naquele grafo.
O exemplo foi conferido rodando o `builder` e o `pagerank` do projeto.

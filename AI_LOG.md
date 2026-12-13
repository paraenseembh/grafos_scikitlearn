# Registro de uso de IA

Registro de ética e metodologia: cada entrada resume uma interação com ferramenta de IA.

## 2026-12-06 — Versão v1 (Claude Code)

```
ai: gera versão v1 do TP (biblioteca, pipeline, algoritmos, testes)

- Pedido: "versão v1 do trabalho" a partir da skill do grupo para o TP.
- IA escreveu: grafolib (AbstractGraph, matriz, lista, GEXF), 52 testes da
  Etapa 1 com equivalência aleatória entre representações, demo, coletor
  REST retomável, parser com regras de modelagem, builder, PageRank ponderado,
  propagação de rótulos, modularidade, estatísticas, app.py, README e
  esqueleto LaTeX SBC.
- Validação: 77 testes pytest passando; PageRank e modularidade conferidos
  contra valores calculados à mão.
- Não feito: coleta real (sem acesso à API nesta sessão); relatório só esqueleto.
- Pendente para o grupo: revisar e entender cada decisão, rodar a coleta,
  escrever a análise e as contribuições individuais.
```

## 2026-12-13 — Pasta `grafos/` (Claude Code)

```
ai: cria pasta grafos/ com os 4 grafos de usuários e suas explicações

- Pedido: "criar os principais grafos de relações entre usuários a partir
  da biblioteca de grafos e da base do scikit-learn, com explicações".
- IA escreveu: grafos/gerar_grafos.py (gera GEXF, arestas.csv, PNG e
  resultados.md por grafo, resumo comparativo e painel), layout
  Fruchterman-Reingold à mão (só para desenho), gerador de dados
  SINTÉTICOS, 4 explicações (discussões, issues, revisão, consolidado)
  com exemplo pequeno e PageRank calculado à mão, e 4 testes novos.
- Validação: 81 testes pytest passando; exemplo das explicações e
  iteração 1 do PageRank conferidos pelo código.
- Não feito: coleta real (sem acesso à API do scikit-learn nesta sessão).
  O exemplo em grafos/exemplo_sintetico/ é FICTÍCIO e não vai no relatório.
- Pendente para o grupo: rodar coletor + parser + gerar_grafos com token
  próprio e conferir as hipóteses das explicações com os dados reais.
```

## 2026-12-13 — Progresso na etapa 3 do coletor (Claude Code)

```
ai: mostra progresso na etapa 3 do coletor

- Pedido: coleta parecia parada na etapa 3 (sem mensagens).
- IA alterou: collector/github_collector.py passa a mostrar total de itens,
  quantos já estavam baixados e progresso a cada 100 requisições.
- Validação: testes pytest passando; comportamento de retomada inalterado.
```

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

## 2026-12-14 — Vídeo-resumo e correção de bot (Claude Code)

```
ai: gera vídeo-resumo e remove scikit-learn-bot dos grafos

- Pedido: gerar um vídeo resumindo o projeto com os dados já coletados.
- IA encontrou: scikit-learn-bot (conta de automação sem sufixo [bot])
  no top-10 de 3 grafos. Adicionado a EXTRA_BOTS no parser, com opção
  --refiltrar para aplicar ao interactions.csv sem o data/raw;
  953 eventos removidos e grafos/scikit-learn regenerado.
- IA escreveu: video/gerar_video.py (19 cenas animadas em matplotlib +
  ffmpeg, números lidos dos resultados), video/resumo_projeto.mp4
  (3min01s, 1080p, sem áudio) e video/roteiro.md (narração sugerida).
- Validação: 81 testes passando; quadros do vídeo conferidos visualmente.
- Pendente para o grupo: revisar as interpretações, gravar a narração e
  conferir se outros logins com "bot" no nome são automação.
```

## 2026-12-14 — Roteiro de narração (Claude Code)

```
ai: reescreve roteiro de narração do vídeo para gravação

- Pedido: roteiro para gravar a narração por cima do vídeo.
- IA escreveu: video/roteiro.md com 19 falas ajustadas ao tempo de cada
  cena (contagem de palavras conferida por script, ~2,3 palavras/s),
  divisão sugerida entre os três integrantes, texto corrido por pessoa,
  dicas de gravação/edição e pronúncia.
- Pendente para o grupo: ensaiar com o vídeo e ajustar a divisão.
```

## 2026-12-14 — Auditoria contra o enunciado oficial (Claude Code)

```
ai: audita o TP contra o enunciado e corrige isPredecessor

- Pedido: conferir se todos os requisitos estão cumpridos, considerando o
  .tex do enunciado enviado pelo aluno.
- IA encontrou: isPredecessor(u,v) testava a aresta (v,u), mas a seção 2.4
  do enunciado define verdadeiro quando existe (u,v). Corrigido na
  AbstractGraph, no teste e na demo; decisão registrada no README.
- IA atualizou: avisos desatualizados no README e em grafos/README.
- Validação: 81 testes passando; demo completa sem falhas inesperadas.
- Pendente para o grupo: relatório SBC (7-15 páginas), figuras do Gephi,
  commits individuais, merge no main, PDF e .zip.
```

## 2026-12-14 — Relatório completo (Claude Code)

```
ai: escreve o relatório SBC com os resultados reais

- Pedido: preencher o relatório completo (escrita por LLM incentivada pela
  disciplina), marcando as figuras do Gephi como pendentes.
- IA escreveu: relatorio/relatorio.tex (todas as seções, 10 tabelas,
  diagrama de classes, execução manual do PageRank, discussão), 10 novas
  referências no .bib e relatorio/figuras/LEIA.md (passo a passo do Gephi).
- Validação: números conferidos contra os resultados; compilado localmente
  com substituto do estilo SBC: 14 páginas, sem erros nem citações quebradas.
- Correções: a análise dos dados reais desmentiu duas frases anteriores
  ("comentários dominam a soma" e "estrelas desconectadas"); ajustadas no
  vídeo, no roteiro e nas explicações de grafos/.
- Pendente para o grupo: figuras do Gephi, contribuições individuais de
  cada integrante, revisão do texto e compilação no Overleaf com o
  template oficial da SBC.
```

## 2026-12-14 — Figuras do Gephi automatizadas (Claude Code)

```
ai: gera as figuras do relatório com o Gephi Toolkit, sem abrir o Gephi

- Pedido: alternativa a montar as figuras manualmente no Gephi (a
  visualização estava com setas gigantes e núcleo amontoado).
- IA escreveu: grafos/gephi/RenderGephi.java (Gephi Toolkit 0.10.1:
  remove isolados, ForceAtlas2 com pesos normalizados e gravidade forte,
  tamanho = PageRank, cor = comunidade, rótulos nos 12 maiores, exporta
  PNG) e gerar_figuras.sh (baixa o toolkit do Maven Central e confere o
  SHA-1). No grafo de issues o tamanho usa o PageRank transposto.
- Relatório: figura 2x2 em página própria, legenda e metodologia
  atualizadas; texto enxugado para voltar a 14 páginas.
- Validação: |V| e |E| das figuras iguais aos do relatório; PDF compilado
  sem erros (com substituto local do estilo SBC).
```

## 2026-12-14 — Contribuições individuais (Claude Code)

```
ai: preenche contribuições individuais no relatório

- Pedido: registrar que Sara e Beatriz produziram os roteiros dos slides,
  do vídeo e da apresentação, revisaram o texto e discutiram em grupo os
  caminhos do projeto.
- IA alterou: seção de contribuições e parágrafo de uso de IA do
  relatorio.tex; nenhuma pendência restante no texto.
- Validação: PDF compilado sem erros, 14 páginas.
```

## 2026-12-14 — Texto corrido de narração (Claude Code)

```
ai: escreve texto corrido de narração a partir das estatísticas

- Pedido: texto único (sem divisão por slide) para o Lucas ler, baseado
  nas estatísticas dos grafos.
- IA escreveu: video/texto_narracao.md (~600 palavras, ~4 min).
- Validação: números conferidos com estatisticas.json, resultados.md e
  parse_report.json; frase de densidade corrigida (consolidado = 0,105%).
```

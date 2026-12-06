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

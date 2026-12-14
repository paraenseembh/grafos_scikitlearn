# Grafo 4: Consolidado

## Definição

| | |
|---|---|
| Vértices | usuários (mapa global, o mesmo dos outros três) |
| Aresta `u → v` | existe se `u → v` existe em **pelo menos um** dos grafos anteriores |
| Peso | soma dos pesos de todas as interações de `u` com `v` (comentário 2, fechamento 3, review 4, merge 5) |

Como os quatro grafos usam o mesmo mapa `login → índice`, o peso consolidado de `u → v` é
exatamente a soma dos pesos de `u → v` nos três grafos específicos.

## Por que este grafo

Dá a visão geral de **quem colabora com quem**, somando todos os tipos de interação com a
ponderação escolhida. É o grafo para responder "quem é central no projeto como um todo".

## No exemplo pequeno

| Aresta | discussões | issues | revisão | consolidado |
|---|---|---|---|---|
| ana → beto | 2 | | 9 | **11** |
| ana → caio | | | 9 | **9** |
| ana → duda | 2 | 3 | | **5** |
| beto → duda | 2 | | | **2** |
| caio → beto | 2 | 3 | 8 | **13** |
| duda → caio | 2 | | | **2** |

6 arestas; o grafo fica fracamente conexo. PageRank: ana 0,038; beto 0,324; caio 0,320;
duda 0,319. No transposto, ana fica em primeiro (0,449).

## O que a soma esconde

Este é o ponto mais interessante para a discussão:

- **Domínio do volume.** Comentários são muito mais numerosos que reviews e merges. Mesmo com
  peso menor, o grafo de discussões tende a dominar o consolidado. Para conferir, compare o
  PageRank do consolidado com o de cada grafo (tabela "Os grafos concordam?" no `resumo.md`):
  se o Spearman consolidado × discussões for muito maior que consolidado × revisão, o
  consolidado está basicamente repetindo as discussões.
- **Papéis diferentes viram um número só.** Uma pessoa que só faz triagem e outra que só revisa
  podem ter o mesmo peso consolidado, embora façam trabalhos diferentes.
- **Sensibilidade aos pesos.** Os pesos 2, 3, 4 e 5 são uma escolha do enunciado. Rodar o
  PageRank **sem pesos** (já calculado no `resultados.md`) mostra quanto o ranking depende deles.

## Como usar no relatório

Apresentar o consolidado como visão geral, mas tirar as conclusões sobre papéis (triagem,
revisão, debate) dos grafos específicos, usando o consolidado para mostrar o que se perde ao somar.

## O que os dados reais mostraram (dez/2025 a nov/2026)

Em **peso**, a revisão domina o consolidado (64% do peso total, contra 32% das discussões).
Em **alcance**, dominam as discussões (1.340 pessoas, contra 396 na revisão). Por isso o ranking
completo do consolidado se parece com o das discussões (Spearman 0,89), mas o topo vem da
revisão: 8 dos 10 primeiros do consolidado também estão no top-10 da revisão.

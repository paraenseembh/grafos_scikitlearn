# Grafo 2: Gerenciamento de issues

## Definição

| | |
|---|---|
| Vértices | usuários (mapa global) |
| Aresta `u → v` | `u` **fechou** uma issue aberta por `v` (u ≠ v) |
| Peso | 3 por fechamento |
| Fonte | `GET /repos/scikit-learn/scikit-learn/issues/{n}` (campo `closed_by`) para cada issue fechada no período |

## Por que este grafo

Fechar uma issue é uma decisão: "isto foi resolvido", "é duplicada", "não vamos fazer". Só quem
tem permissão de triagem consegue fechar issues de outras pessoas, então este grafo revela o
**trabalho de triagem** do projeto, que costuma ser invisível nas contagens de commits.

Peso 3: mais que um comentário (é uma decisão com efeito), menos que revisão e merge (não altera
o código).

## Decisões de modelagem

- Só **issues** entram; PRs fechados ou mergeados ficam no grafo de revisão.
- Quem fecha a própria issue (o caso mais comum: "resolvido, obrigado") é descartado: seria laço
  e não representa relação entre duas pessoas.
- A data considerada é a do **fechamento** (`closed_at`), e não a de abertura.
- Fechamentos automáticos por PR ("Fixes #123") costumam aparecer com `closed_by` = quem fez o merge do
  PR (conferir nos dados reais). Isso é coerente: foi essa pessoa que tomou a decisão de integrar a correção.

## No exemplo pequeno

| Evento | Aresta | Peso |
|---|---|---|
| ana fecha issue #11 (de duda) | ana → duda | 3 |
| caio fecha issue #12 (de beto) | caio → beto | 3 |

São duas arestas **sem nenhum vértice em comum**: o grafo tem 2 componentes fracos não triviais
(mais os isolados). PageRank: beto e duda 0,325 (recebem), ana e caio 0,175.
No transposto a ordem inverte: ana e caio, que fizeram a triagem, ficam em cima.

## O que esperar no scikit-learn (hipóteses)

- É o grafo **mais esparso**: poucos fechamentos por pessoa, formando várias **estrelas**
  (um mantenedor no centro, ligado a muitos autores de issues que aparecem uma vez só).
- Muitos componentes fracos pequenos e grau de entrada máximo baixo (raramente alguém tem muitas
  issues fechadas por terceiros).
- Grau de saída concentrado em poucas pessoas: a equipe de triagem.
- A modularidade costuma sair **alta**, mas isso é efeito das estrelas desconectadas e não
  de "grupos de trabalho". Vale comentar isso no relatório.

## Limitações

Issues fechadas por bots de "stale" são descartadas junto com os bots. Issues convertidas em
discussões ou transferidas para outro repositório podem sumir da coleta.

## O que os dados reais mostraram (dez/2025 a nov/2026)

As estrelas se confirmaram, mas **não estão desconectadas**: os 313 usuários ativos formam um
único componente fraco, porque as estrelas se ligam pelos próprios triadores. Só 18 pessoas
fecharam issues de outros (os 5 primeiros emitem 72% do peso), e a modularidade alta
(Q = 0,57) vem dessa topologia em estrelas, não de equipes. Detalhes em
[`scikit-learn/issues/resultados.md`](scikit-learn/issues/resultados.md) e no relatório.

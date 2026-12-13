# Grafo 1: Discussões

## Definição

| | |
|---|---|
| Vértices | usuários (mapa global) |
| Aresta `u → v` | `u` comentou em uma issue ou PR **aberta por `v`** |
| Peso | 2 por comentário, somado ao longo do período |
| Fonte | `GET /repos/scikit-learn/scikit-learn/issues/comments` (cobre issues **e** PRs) |

## Por que este grafo

Comentar é a forma de colaboração mais barata e mais comum: tirar dúvida, sugerir abordagem,
pedir exemplo mínimo, discutir API. É o grafo com **mais vértices e mais arestas** e mostra o
lado "social" do projeto, incluindo usuários que nunca escrevem código.

Peso 2 (o menor) porque um comentário não exige responsabilidade sobre o resultado: qualquer
pessoa pode comentar, mas só mantenedores fecham, aprovam e fazem merge.

## Decisões de modelagem

- **Alvo = autor do item**, não os comentaristas anteriores. A alternativa ("comentário responde
  a todos os anteriores") criaria arestas demais em threads longas e inventaria relações que a
  API não registra (o GitHub não diz a quem um comentário responde).
- Comentar o próprio item é descartado (seria laço).
- Comentários **inline de revisão** ficam fora: pertencem a uma review, que já é contada com
  peso 4 no grafo de revisão. Assim nada é contado duas vezes.

## No exemplo pequeno

| Evento | Aresta | Peso |
|---|---|---|
| ana comenta PR #10 (de beto) | ana → beto | 2 |
| caio comenta PR #10 (de beto) | caio → beto | 2 |
| beto comenta issue #11 (de duda) | beto → duda | 2 |
| ana comenta issue #11 (de duda) | ana → duda | 2 |
| beto comenta issue #12 (dele mesmo) | descartado | |
| duda comenta PR #13 (de caio) | duda → caio | 2 |

| Vértice | grau entrada | grau saída |
|---|---|---|
| ana | 0 | 2 |
| beto | 2 | 1 |
| caio | 1 | 1 |
| duda | 2 | 1 |

PageRank (d = 0,85): ana 0,038; beto 0,321; caio 0,315; duda 0,326.
`ana` tem o menor PageRank porque ninguém comenta nos itens dela (ela não abriu nenhum), embora
seja quem mais comenta. No grafo transposto (quem age) ela fica em primeiro (0,312).

## O que esperar no scikit-learn (hipóteses para conferir com os dados reais)

- Grafo grande e esparso, com um componente gigante e muitos usuários de um comentário só.
- Grau de entrada alto para quem abre muitas issues ou PRs que geram debate (propostas de API,
  bugs difíceis); grau de saída alto para mantenedores que fazem triagem respondendo issues.
- Este grafo tende a **dominar o consolidado**, porque tem muito mais eventos que os outros.

## Limitações

Discussões fora do GitHub (lista de e-mails, Discord, reuniões de mantenedores) não aparecem.
Reações (emoji) não são contadas.

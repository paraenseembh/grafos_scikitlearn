# Grafo 3: Revisão e integração

## Definição

| | |
|---|---|
| Vértices | usuários (mapa global) |
| Aresta `u → v` | `u` submeteu uma **review** no PR de `v` (peso 4) ou fez o **merge** do PR de `v` (peso 5) |
| Peso | soma de 4 por review submetida e 5 por merge |
| Fontes | `GET /pulls/{n}/reviews` (campo `state`) e `GET /pulls/{n}` (campo `merged_by`) |

## Por que este grafo

É o grafo do **controle de qualidade**. O scikit-learn exige, em regra, duas aprovações de
mantenedores antes do merge, então quem revisa e quem integra são as pessoas que decidem o que
entra na biblioteca. É o grafo mais próximo da "estrutura de poder" do projeto.

Pesos mais altos porque revisar exige ler e entender o código do outro (4), e fazer merge é
assumir a responsabilidade final (5).

## Decisões de modelagem

- **Aprovação é uma review**: cada submissão conta 4 uma única vez, seja `APPROVED`,
  `CHANGES_REQUESTED` ou `COMMENTED`. Contar a aprovação como evento separado seria contagem dupla.
- Reviews `PENDING` (rascunho não enviado) são ignoradas.
- Várias reviews da mesma pessoa no mesmo PR (pede mudança, depois aprova) contam várias vezes:
  refletem rodadas reais de revisão.
- Review e merge do próprio PR são descartados.
- Comentários inline ficam embutidos na review correspondente.

## No exemplo pequeno

| Evento | Aresta | Peso |
|---|---|---|
| ana aprova PR #10 (de beto) | ana → beto | 4 |
| caio pede mudanças no PR #10 | caio → beto | 4 |
| caio aprova PR #10 | caio → beto | +4 = 8 |
| ana faz merge do PR #10 | ana → beto | +5 = 9 |
| ana revisa PR #13 (de caio) | ana → caio | 4 |
| ana faz merge do PR #13 | ana → caio | +5 = 9 |

Arestas finais: ana → beto (9), ana → caio (9), caio → beto (8). `duda` fica isolada.

### PageRank à mão: primeira iteração

N = 4, d = 0,85, PR inicial = 0,25 para todos. Pesos de saída: W(ana) = 18, W(caio) = 8.
beto e duda não têm saída (dangling), então D = 0,25 + 0,25 = 0,5.

Base para todos: (1 − 0,85)/4 + 0,85 · 0,5/4 = 0,0375 + 0,10625 = **0,14375**.

| Vértice | Contribuições que chegam | PR após a iteração 1 |
|---|---|---|
| ana | nenhuma | 0,14375 |
| beto | 0,85 · (0,25 · 9/18 + 0,25 · 8/8) = 0,31875 | **0,46250** |
| caio | 0,85 · (0,25 · 9/18) = 0,10625 | 0,25000 |
| duda | nenhuma | 0,14375 |

Valores finais (12 iterações, tol = 1e-6): ana 0,165; **beto 0,435**; caio 0,235; duda 0,165.
beto recebe de dois revisores, e um deles (caio) também é revisado por alguém. No transposto,
**ana** fica em primeiro (0,437): ela revisa e integra os PRs dos dois.

## O que esperar no scikit-learn (hipóteses)

- Assimetria forte: **poucos** vértices com grau de saída alto (os mantenedores) e muitos com
  grau de entrada (os contribuidores que abrem PRs).
- O PageRank do grafo original destaca **autores** cujos PRs atraem várias rodadas de review;
  o PageRank do transposto destaca os **revisores** centrais. Comparar os dois é um bom ponto da
  discussão.
- Comunidades podem corresponder a **módulos** do scikit-learn (cada mantenedor revisa mais certas
  áreas, como árvores, pré-processamento, documentação).

## Limitações

Mantenedores também aprovam por comentário ("LGTM") sem usar a ferramenta de review; isso cai no
grafo de discussões. PRs fechados sem merge não geram aresta de merge, mas as reviews deles contam.

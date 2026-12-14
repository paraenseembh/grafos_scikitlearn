# Roteiro de narração do vídeo `resumo_projeto.mp4`

Vídeo de **3min01s**, 19 cenas, sem áudio. As falas foram escritas para caber no tempo de cada
cena numa fala calma (cerca de 2,3 palavras por segundo), deixando ~1 segundo de folga.
Comece a falar **meio segundo depois** de a cena aparecer: o título entra primeiro.

## Divisão entre o grupo

| Quem | Cenas | Tempo de fala |
|---|---|---|
| Lucas | Capa, Duas etapas, Biblioteca, Pipeline, Limitações, Conclusões | 55 s |
| Sara | Dados, Modelagem, Quatro grafos, Discussões, Issues, Revisão, Consolidado | 67 s |
| Beatriz | Algoritmos, Quem age e quem recebe, Volume não é importância, O que o consolidado esconde, Comunidades, E sem os pesos? | 59 s |

A divisão é só uma sugestão: troquem como quiserem, de preferência de forma coerente com quem
fez cada parte do trabalho (o professor pode perguntar sobre ela).

## Roteiro cena a cena

### 1. Capa · 0:00 a 0:07 · **Lucas**

*Na tela: título azul e nomes do grupo.*

> Quem colabora com quem no scikit-learn? É isso que este trabalho investiga.

### 2. Duas etapas · 0:07 a 0:16 · **Lucas**

*Na tela: caixas Etapa 1 e Etapa 2.*

> Primeiro, criamos do zero uma biblioteca de grafos. Depois, usamos ela para analisar a colaboração no GitHub.

### 3. Biblioteca · 0:16 a 0:26 · **Lucas**

*Na tela: AbstractGraph com matriz e lista.*

> Uma classe abstrata define a interface, com duas implementações: matriz e lista. Os testes exigem respostas idênticas das duas.

### 4. Pipeline · 0:26 a 0:36 · **Lucas**

*Na tela: Coletor → Parser → Builder → Algoritmos → Gephi.*

> Coletamos doze meses de dados pela API do GitHub. Cada etapa é separada, então toda a análise pode ser reproduzida.

### 5. Dados · 0:36 a 0:47 · **Sara**

*Na tela: contadores de eventos subindo.*

> Foram mais de cinco mil comentários, quatro mil reviews e oitocentos merges. Descartamos autointerações e bots, inclusive o scikit-learn-bot.

### 6. Modelagem · 0:47 a 0:57 · **Sara**

*Na tela: tabela interação, grafo e peso.*

> Aresta de u para v: u agiu no item de v. Pesos vão de dois a cinco e se somam.

### 7. Quatro grafos · 0:57 a 1:07 · **Sara**

*Na tela: tabela de estatísticas.*

> São quatro grafos sobre quase mil e seiscentos usuários. Todos muito esparsos, mas com um componente gigante.

### 8. Discussões · 1:07 a 1:16 · **Sara**

*Na tela: figura do grafo de discussões.*

> O de discussões é o maior: mais de mil pessoas, muitas com um único comentário.

### 9. Issues · 1:16 a 1:25 · **Sara**

*Na tela: figura do grafo de issues (estrelas coloridas).*

> No de issues aparecem estrelas: poucos mantenedores fazem a triagem das issues de muita gente.

### 10. Revisão · 1:25 a 1:34 · **Sara**

*Na tela: figura do grafo de revisão.*

> O de revisão é o controle de qualidade: poucos revisores no centro e muitos autores em volta.

### 11. Consolidado · 1:34 a 1:43 · **Sara**

*Na tela: figura do grafo consolidado.*

> O consolidado soma tudo. O tamanho do vértice é o PageRank, e a cor, a comunidade.

### 12. Algoritmos · 1:43 a 1:53 · **Beatriz**

*Na tela: caixas PageRank e Propagação de rótulos.*

> Implementamos à mão o PageRank ponderado, que mostra quem recebe atenção, e a propagação de rótulos, que encontra comunidades.

### 13. Quem age e quem recebe · 1:53 a 2:05 · **Beatriz**

*Na tela: barras azuis (age) e laranja (recebe).*

> À esquerda, quem mais age: mantenedores como ogrisel e jeremiedbb. À direita, quem mais recebe: autores de PRs muito revisados.

### 14. Volume não é importância · 2:05 a 2:14 · **Beatriz**

*Na tela: barras de Spearman por grafo.*

> Abrir muitas issues e PRs tem pouca relação com ser central: volume não é importância.

### 15. O que o consolidado esconde · 2:14 a 2:23 · **Beatriz**

*Na tela: barras: discussões 0,89, revisão 0,46.*

> O consolidado se parece com as discussões e pouco com a revisão. Os comentários dominam a soma.

### 16. Comunidades · 2:23 a 2:34 · **Beatriz**

*Na tela: Q de revisão, discussões e issues.*

> Na revisão, um único núcleo revisa quase tudo. Nas discussões, dois grupos grandes, mas instáveis. Nas issues, a modularidade alta vem das estrelas.

### 17. E sem os pesos? · 2:34 a 2:42 · **Beatriz**

*Na tela: barras perto de 1,00.*

> Sem os pesos, os rankings quase não mudam. As conclusões não dependem dessa escolha.

### 18. Limitações · 2:42 a 2:51 · **Lucas**

*Na tela: lista de limitações.*

> Não vemos conversas fora do GitHub, olhamos só doze meses e simplificamos o alvo de cada interação.

### 19. Conclusões · 2:51 a 3:01 · **Lucas**

*Na tela: tela azul com as conclusões.*

> Um núcleo pequeno sustenta o projeto, volume não é centralidade, e tudo foi feito com a nossa própria biblioteca. Obrigado!

## Texto corrido por pessoa (para ler no celular enquanto grava)

**Lucas**

Quem colabora com quem no scikit-learn? É isso que este trabalho investiga.

Primeiro, criamos do zero uma biblioteca de grafos. Depois, usamos ela para analisar a colaboração no GitHub.

Uma classe abstrata define a interface, com duas implementações: matriz e lista. Os testes exigem respostas idênticas das duas.

Coletamos doze meses de dados pela API do GitHub. Cada etapa é separada, então toda a análise pode ser reproduzida.

Não vemos conversas fora do GitHub, olhamos só doze meses e simplificamos o alvo de cada interação.

Um núcleo pequeno sustenta o projeto, volume não é centralidade, e tudo foi feito com a nossa própria biblioteca. Obrigado!

**Sara**

Foram mais de cinco mil comentários, quatro mil reviews e oitocentos merges. Descartamos autointerações e bots, inclusive o scikit-learn-bot.

Aresta de u para v: u agiu no item de v. Pesos vão de dois a cinco e se somam.

São quatro grafos sobre quase mil e seiscentos usuários. Todos muito esparsos, mas com um componente gigante.

O de discussões é o maior: mais de mil pessoas, muitas com um único comentário.

No de issues aparecem estrelas: poucos mantenedores fazem a triagem das issues de muita gente.

O de revisão é o controle de qualidade: poucos revisores no centro e muitos autores em volta.

O consolidado soma tudo. O tamanho do vértice é o PageRank, e a cor, a comunidade.

**Beatriz**

Implementamos à mão o PageRank ponderado, que mostra quem recebe atenção, e a propagação de rótulos, que encontra comunidades.

À esquerda, quem mais age: mantenedores como ogrisel e jeremiedbb. À direita, quem mais recebe: autores de PRs muito revisados.

Abrir muitas issues e PRs tem pouca relação com ser central: volume não é importância.

O consolidado se parece com as discussões e pouco com a revisão. Os comentários dominam a soma.

Na revisão, um único núcleo revisa quase tudo. Nas discussões, dois grupos grandes, mas instáveis. Nas issues, a modularidade alta vem das estrelas.

Sem os pesos, os rankings quase não mudam. As conclusões não dependem dessa escolha.

## Como gravar

1. **Leiam em voz alta 2 ou 3 vezes** com o vídeo rodando antes de gravar. Se alguma fala não
   couber, cortem palavras, não acelerem.
2. **Gravem o áudio separado**, cada um a sua parte, com o celular a uns 20 cm da boca, num
   lugar silencioso (cobertores e armários com roupa ajudam a tirar eco).
3. **Juntem no editor**: CapCut, Shotcut ou DaVinci Resolve (todos gratuitos). Coloquem o vídeo
   numa trilha e cada fala na trilha de áudio, alinhando o início pelo tempo da cena.
4. Se uma fala ficar maior que a cena, no editor dá para **congelar o último quadro** da cena
   por 1 ou 2 segundos.
5. Exportem em MP4, 1080p.

## Termos para pronunciar igual

- *scikit-learn*: "sái-kit lârn"
- *PageRank*: "péig-rénk"
- *merge*: "mârdj"; *review*: "riviú"; *issues*: "íxius"
- *ogrisel* e *jeremiedbb* são logins do GitHub; podem soletrar ou dizer "os mantenedores".

## Se os dados mudarem

Os números do vídeo vêm de `grafos/scikit-learn/`. As falas usam valores arredondados
("mais de cinco mil comentários", "quase mil e seiscentos usuários"); confiram se continuam
verdadeiros depois de rodar `python -m grafos.gerar_grafos` e `python -m video.gerar_video`.

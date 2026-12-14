# Roteiro do vídeo `resumo_projeto.mp4`

Vídeo de 3min01s, 1920x1080, **sem áudio**: cada cena traz uma frase-resumo na faixa inferior.
O texto abaixo é uma sugestão de **narração** para gravar por cima (cerca de 130 palavras
por minuto cabem no tempo de cada cena). Dá para dividir as cenas entre os três integrantes.

Para gerar de novo (na raiz do repositório, precisa do `ffmpeg` instalado):

```bash
python -m video.gerar_video
```

Os números do vídeo são lidos de `grafos/scikit-learn/` e `data/parse_report.json`: se os dados
mudarem, basta rodar `python -m grafos.gerar_grafos` e depois o comando acima.

| Tempo | Cena | Narração sugerida |
|---|---|---|
| 0:00 | Capa | Neste trabalho, investigamos quem colabora com quem no scikit-learn, uma das bibliotecas de aprendizado de máquina mais usadas do mundo. |
| 0:07 | Duas etapas | O trabalho tem duas etapas. Primeiro, construímos do zero uma biblioteca de grafos direcionados. Depois, usamos essa biblioteca para modelar a colaboração no GitHub. Nenhuma biblioteca de grafos pronta foi usada. |
| 0:16 | Biblioteca | A classe abstrata concentra tudo que independe da representação. Implementamos matriz e lista de adjacência. Os testes aplicam as mesmas operações aleatórias nas duas e exigem respostas idênticas. |
| 0:26 | Pipeline | Coletamos doze meses do repositório pela API do GitHub. O coletor salva o JSON bruto, o parser aplica as regras, o builder monta os grafos e os algoritmos produzem os resultados e os arquivos do Gephi. |
| 0:36 | Dados | Ficamos com cerca de cinco mil comentários, quatro mil reviews e oitocentos merges. Descartamos autointerações, porque o grafo não admite laços, e eventos de bots, inclusive o scikit-learn-bot, que identificamos olhando os dados. |
| 0:47 | Modelagem | Uma aresta de u para v significa que u agiu sobre algo que v abriu. Cada interação tem um peso, de dois para comentário até cinco para merge, e os pesos se somam no mesmo par. |
| 0:57 | Quatro grafos | São quatro grafos sobre o mesmo conjunto de usuários. Todos são muito esparsos, mas a maior parte das pessoas está num componente gigante. |
| 1:07 | Discussões | O grafo de discussões é o maior: muita gente participa com um único comentário. |
| 1:16 | Issues | No grafo de issues aparecem estrelas: poucos mantenedores fazem a triagem das issues de muitas pessoas. |
| 1:25 | Revisão | O grafo de revisão mostra o controle de qualidade: um núcleo pequeno de revisores ligado a muitos autores de pull requests. |
| 1:34 | Consolidado | O consolidado soma tudo. O tamanho do vértice é o PageRank e a cor é a comunidade. |
| 1:43 | Algoritmos | Implementamos o PageRank ponderado, que rodamos no grafo original para ver quem recebe atenção e no transposto para ver quem age, e a propagação de rótulos, avaliada pela modularidade. |
| 1:53 | Quem age e quem recebe | Do lado de quem age aparecem os mantenedores. Do lado de quem recebe estão autores cujos PRs passam por muitas revisões. |
| 2:05 | Volume | Abrir muitas issues e PRs tem correlação fraca com a centralidade: volume de atividade não é o mesmo que importância na rede. |
| 2:14 | O que a soma esconde | O consolidado se parece muito com o grafo de discussões e pouco com o de revisão: como há muito mais comentários, eles dominam a soma. |
| 2:23 | Comunidades | Na revisão não há grupos separados: um único núcleo revisa quase tudo. Nas discussões surgem dois grupos grandes, mas eles mudam entre as execuções. A modularidade alta das issues vem das estrelas, não de times. |
| 2:34 | Pesos | Sem os pesos, os rankings praticamente não mudam, então as conclusões não dependem da escolha dos pesos. |
| 2:42 | Limitações | O estudo não vê conversas fora do GitHub, cobre só doze meses e simplifica o alvo de cada evento. |
| 2:51 | Conclusões | Em resumo: um núcleo pequeno sustenta a revisão, volume não é centralidade, a soma esconde papéis, e tudo isso foi feito com a nossa própria biblioteca. |

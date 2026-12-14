# Texto de narração: os resultados em texto corrido

Texto para ler em voz alta, de uma vez, sem divisão por slide. Tem cerca de 600 palavras,
o que dá **uns 4 minutos** de leitura calma (é mais longo que o vídeo de 3 minutos: serve para a apresentação ou para uma narração própria). Os números foram arredondados para a fala e
conferidos com `grafos/scikit-learn/` e `data/parse_report.json`.

---

Nós analisamos doze meses do repositório do scikit-learn no GitHub, de dezembro de 2025 a novembro de 2026. Nesse período, 1.597 pessoas aparecem nos dados, e registramos pouco mais de dez mil interações entre elas: cerca de cinco mil comentários, quatro mil revisões de código, oitocentos e quarenta merges e quatrocentas e setenta issues fechadas. Antes de chegar a esses números, limpamos bastante coisa. Descartamos quase seis mil autointerações, como alguém comentando a própria issue, porque o nosso grafo não admite laços, e cerca de dois mil eventos de bots, incluindo o scikit-learn-bot, uma conta automática que só identificamos olhando os dados.

Com isso, montamos quatro grafos. O primeiro número que chama a atenção é a densidade: em todos eles, cada pessoa se liga a, no máximo, cerca de um décimo de um por cento das outras. São redes muito esparsas. Mesmo assim, em cada uma, mais de noventa por cento dos participantes ativos estão em um único componente conectado. Ou seja, quase todo mundo está ligado a todo mundo por algum caminho, mesmo interagindo com poucas pessoas.

A rede de discussões é a maior: 1.340 pessoas. Mas quase dois terços delas têm uma única ligação: aparecem, comentam uma vez e vão embora. Nas outras redes, a concentração é ainda mais forte. Só dezoito pessoas fecharam issues de outros usuários no ano inteiro, e as cinco mais ativas respondem por setenta e dois por cento desse trabalho. Na revisão de código, setenta e oito pessoas revisaram ou integraram PRs de outros, enquanto trezentas e cinquenta e sete tiveram PRs revisados. E dez revisores concentram setenta e oito por cento de todo o peso da revisão.

Quando aplicamos o PageRank para ver quem mais age sobre o trabalho dos outros, o resultado se repete em todas as redes: os mesmos quatro mantenedores, ogrisel, lorentzenchr, jeremiedbb e lesteve, aparecem entre os cinco primeiros nas discussões, na triagem de issues e na revisão. São as mesmas poucas pessoas que debatem, organizam e decidem o que entra no código.

Também comparamos o volume de atividade com a importância na rede. A correlação entre o número de itens que alguém abriu e o seu PageRank fica entre zero vírgula zero sete e zero vírgula quarenta e nove, dependendo da rede. É fraca. Abrir muitas issues e PRs não coloca ninguém no centro; o que conta é de quem você recebe atenção.

Testamos também se os pesos que escolhemos mudariam as conclusões. Sem os pesos, os rankings praticamente não mudam: a correlação fica entre zero vírgula noventa e sete e um. Então os resultados não dependem dessa escolha.

O grafo consolidado, que soma tudo, esconde uma tensão interessante. Em peso, a revisão domina, com sessenta e quatro por cento do total. Mas, em alcance, dominam as discussões, que envolvem mais de três vezes mais pessoas. Por isso a ordem geral do consolidado se parece com a das discussões, mas o topo vem da revisão: oito dos dez primeiros coincidem.

Por fim, procuramos comunidades. Na revisão, não há divisão: quase todos os participantes, 347 de 396, caem em um único grupo, e a modularidade fica em zero vírgula zero dois. Nas discussões, aparecem dois grupos grandes, mas eles mudam de uma execução para outra. E nas issues a modularidade é alta, zero vírgula cinquenta e sete, mas isso vem do formato em estrela em torno dos poucos triadores, e não de equipes separadas.

Em resumo, o scikit-learn funciona com um núcleo pequeno e estável de mantenedores cercado por uma periferia ampla. Volume não é o mesmo que importância, e somar todas as interações esconde o papel de cada pessoa.

Problema: O Rato no Labirinto

Problema: beecrowd 1799 - The Rat in a Maze

📌 Descrição do Problema

Um labirinto é descrito como um conjunto de pontos nomeados (letras ou palavras) ligados por passagens que valem nos dois sentidos. 
O rato começa em Entrada, precisa passar pelo ponto do queijo (*) e terminar em Saida, sempre pelo menor caminho possível. 
A resposta é a quantidade de pontos que ele percorre nesse trajeto, contando duas vezes um ponto em que ele passa duas vezes (uma indo ao queijo e outra indo à saída).

💡 Abordagem

O labirinto é um grafo não direcionado, e o trajeto do rato tem duas partes independentes: de Entrada até * e de * até Saida. 
O menor caminho total é a soma dos menores caminhos de cada parte, então basta calcular as duas distâncias.

Leio todas as ligações e monto a lista de adjacência. Como os nomes são strings (Entrada, GO, *), uso um dicionário em vez de índices.
Faço uma BFS a partir de Entrada e pego a distância até *.
Faço outra BFS a partir de * e pego a distância até Saida.
A resposta é a soma das duas distâncias.

Como a BFS conta arestas e cada aresta percorrida chega a um ponto novo, a distância em arestas já é o número de pontos visitados, sem contar a Entrada. 
É isso que bate com os exemplos (8 e 6). Um ponto repetido entre as duas partes é contado duas vezes de forma natural, porque cada BFS é independente.

❌ O Que Não Funcionou
Mapear letras para índices: copiei a ideia do problema dos componentes conexos (ord(c) - 97), mas aqui os pontos podem ser palavras como GO ou Entrada. Troquei para dicionário.

📊 Análise de Complexidade
Tempo:
Cada BFS visita cada ponto uma vez e olha cada ligação duas vezes (uma de cada ponta), então custa O(P + L). 
Como são duas BFS, o total continua O(P + L). Com P ≤ 4000 e L ≤ 5000, é praticamente instantâneo, e por isso o juiz mostra tempo 0.000.

Espaço:
A lista de adjacência ocupa O(P + L), e os dicionários de distância e a fila ocupam O(P). Total: O(P + L).

🔍 Corretude
A BFS em grafo não ponderado devolve a menor distância em número de arestas, porque explora os vértices em ordem crescente de distância.
Qualquer trajeto válido do rato é a concatenação de um caminho Entrada -> * e de um caminho * -> Saida. O custo total é a soma dos custos, e as duas partes não interferem uma na outra.
Logo, o mínimo da soma é a soma dos mínimos: o menor Entrada -> * mais o menor * -> Saida.
A contagem em arestas equivale à contagem de pontos visitados sem a Entrada, que é o que os exemplos mostram.
Pontos repetidos entre as duas partes entram duas vezes, como o enunciado pede.

🚀 O Que Poderia ser Melhorado
Uma BFS só: como o grafo é não direcionado, a distância de * até Saida é igual à de Saida até *. Dá para fazer uma única BFS a partir de * e somar dist[Entrada] + dist[Saida], reduzindo o trabalho pela metade.
Caminho inexistente: o enunciado não trata o caso em que * ou Saida não são alcançáveis. O código assume que sempre são, e um KeyError aconteceria caso contrário. Em um contexto real, valeria tratar isso.
Organização do código: separar leitura, BFS e saída em funções deixaria o programa mais fácil de testar.
Complexidade: não dá para melhorar assintoticamente, já que só ler a entrada já custa O(L).

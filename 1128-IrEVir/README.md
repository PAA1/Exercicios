Problema: 1128 - Vai e Volta (Come and Go)

📌 Descrição do Problema

Neste problema, recebemos N interseções de uma cidade ligadas por ruas de mão única e de mão dupla, e precisamos verificar se dá para ir de qualquer interseção a qualquer outra, nos dois sentidos. Para cada caso de teste, imprime 1 se isso for possível e 0 caso contrário. A entrada tem vários casos e termina com 0 0.

💡 Abordagem

Percebi que o problema pede para saber se o grafo direcionado é fortemente conexo. Também notei que não preciso testar todos os pares de vértices, porque posso usar o vértice 1 como ponto de referência:

Montei dois grafos: o original e o invertido (com todas as arestas no sentido contrário). Uma rua de mão única de V para W entra de V para W no original e de W para V no invertido. Uma rua de mão dupla entra nos dois sentidos em ambos.
Fiz uma DFS iterativa a partir do 1 no grafo original. Se ela visitar os N vértices, o 1 chega em todo mundo.
Fiz outra DFS a partir do 1 no grafo invertido. Se ela visitar os N vértices, todo mundo chega no 1.
Se as duas buscas cobrirem todos os vértices, a resposta é 1. Senão, é 0.

❌ O Que Não Funcionou

-Só uma DFS a partir do 1: no começo fiz apenas a busca no grafo original. Passou nos dois primeiros exemplos, mas errei o terceiro, porque o 1 chega ao 3 sem que o 3 consiga voltar. A busca no grafo invertido resolveu isso.
-BFS/DFS a partir de cada vértice: funcionaria, mas custa O(N * (N + M)), que com N = 2000 e M na casa dos milhões é pesado demais para o limite de 1 segundo. Descartei antes de implementar.

📊 Análise de Complexidade

Tempo:
Por caso de teste, cada uma das minhas duas buscas visita cada vértice uma vez e cada aresta uma vez, então custa O(N + M). Construir os dois grafos também é O(N + M). O total é O(N + M) por caso. Como M pode chegar a cerca de 2 milhões, leio toda a entrada de uma vez com sys.stdin.read().split() para ficar dentro do limite.

Espaço:
As duas listas de adjacência ocupam O(N + M), e o vetor de visitados e a pilha ocupam O(N). Total: O(N + M).

🔍 Corretude

Se o grafo é fortemente conexo, o vértice 1 chega a todos e todos chegam ao 1, então as duas buscas visitam os N vértices e minha resposta é 1.
Reciprocamente, se a busca no grafo original alcança todos, o 1 chega a todo vértice. Se a busca no invertido alcança todos, todo vértice chega ao 1, porque um caminho do 1 até v no invertido corresponde a um caminho de v até o 1 no original.
Para quaisquer V e W, existe então o caminho de V até o 1 e depois até W, e também de W até o 1 e depois até V. Logo o grafo é fortemente conexo.
Se uma das buscas deixa algum vértice de fora, esse vértice não alcança o 1 ou não é alcançado por ele, e a condição falha, então respondo 0.
Por isso posso escolher o vértice 1 de forma arbitrária: em um grafo fortemente conexo, qualquer vértice serviria.

🚀 O Que Poderia ser Melhorado

Saída antecipada: se a primeira busca já falhar, posso pular a segunda e responder 0 direto.

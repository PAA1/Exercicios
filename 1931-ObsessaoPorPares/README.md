Problema: Obsessão por Pares - 1931

📌 Descrição do Problema

Neste problema, recebemos um mapa de cidades ligadas por estradas de mão dupla, cada uma com um pedágio. Patricia sai da cidade 1 e precisa chegar à cidade C, mas só aceita pagar uma quantidade par de pedágios. Para cada caso de teste, imprimimos o menor valor total de pedágios que ela pode pagar nessas condições, ou -1 se não existir nenhum caminho com número par de pedágios. A entrada tem vários casos e termina no fim do arquivo.

💡 Abordagem

Percebi que o problema é um caminho mínimo comum com uma restrição de paridade, e que dá para colocar a restrição dentro do próprio grafo. Em vez de guardar só a cidade, guardo a cidade junto com a paridade da quantidade de pedágios pagos até ali:

Cada cidade vira dois estados: (cidade, par) e (cidade, ímpar).
O estado inicial é (1, par) com custo 0.
Cada estrada entre u e v com pedágio G liga (u, p) a (v, outra paridade) com custo G, nos dois sentidos. Cada pedágio pago inverte a paridade.
Rodo Dijkstra com heap a partir do estado inicial. A resposta é a menor distância até (C, par). Se esse estado não for alcançado, imprimo -1.

Uma mesma cidade pode ser visitada duas vezes, uma em cada paridade, e isso é permitido. É assim que a busca encontra caminhos que precisam dar uma volta para acertar a paridade.

❌ O Que Não Funcionou
Dijkstra comum e checar a paridade no final: no começo calculei o menor caminho até a cidade C e só verifiquei se ele tinha número par de arestas. Quando era ímpar, eu não tinha como achar o melhor caminho par, porque o Dijkstra comum guarda só uma distância por cidade. Percebi que precisava de um estado por paridade.
Esquecer que as estradas são de mão dupla: na primeira versão adicionei cada estrada em um sentido só, e o resultado ficou errado no exemplo. Tive que inserir a aresta nos dois sentidos.

📊 Análise de Complexidade

Tempo:
O grafo expandido tem 2C estados e 4V arestas direcionadas (cada estrada vira duas arestas, e cada uma existe nas duas paridades). O Dijkstra com heap custa O((C + V) log C) por caso de teste. Com C no máximo 10000 e V no máximo 50000, fica bem dentro do limite de 1 segundo.

Espaço:
A lista de adjacência ocupa O(C + V), a tabela de distâncias ocupa O(C) (duas posições por cidade) e o heap guarda no máximo O(V) entradas. Total: O(C + V).

🔍 Corretude

Cada caminho no grafo expandido, começando em (1, par), corresponde a um caminho no grafo original com a mesma soma de pedágios, e a paridade do estado indica a paridade da quantidade de pedágios pagos até aquele ponto.
Terminar em (C, par) significa então que cheguei em C pagando uma quantidade par de pedágios, e o custo do caminho é a soma deles.
Como todos os pedágios são positivos, o Dijkstra devolve a menor distância até cada estado. Logo, a distância até (C, par) é o menor custo entre todos os caminhos válidos.
Se (C, par) não é alcançado, não existe caminho com número par de pedágios, e a resposta -1 está correta.
Caminhos que repetem cidades ou estradas também são considerados, e isso é necessário. Em alguns casos o melhor caminho par passa duas vezes pela mesma estrada para ajustar a paridade.

🚀 O Que Poderia ser Melhorado

Saída antecipada: posso parar o Dijkstra assim que o estado (C, par) sair do heap, porque a distância dele já é a final.
Organização do código: separar leitura, construção do grafo e Dijkstra em funções deixaria o programa mais fácil de testar.

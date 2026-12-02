Problema: Componentes Conexos

📌 Descrição do Problema

Dado um grafo não direcionado com até 26 vértices (letras de a a z, sempre começando em a), é preciso separar os vértices em componentes conexos, ou seja, grupos em que todo vértice consegue chegar em qualquer outro por algum caminho. Para cada caso de teste, imprime-se um componente por linha, com os vértices em ordem alfabética e uma vírgula depois de cada um, e no final a quantidade de componentes. Vértices sem nenhuma aresta formam componentes de um único elemento.

💡 Abordagem

A ideia é usar a própria definição: "existe caminho entre u e v" divide o grafo em grupos que não se misturam. Então basta descobrir quem é alcançável a partir de quem.

Monto uma lista de adjacência com V posições (a = 0, b = 1, ...). Como o grafo é não direcionado, cada aresta é adicionada nos dois sentidos.
Percorro os vértices de a até o último. Se o vértice ainda não foi visitado, ele é o começo de um componente novo e faço uma DFS (iterativa, com pilha) a partir dele.
Tudo que a DFS alcança entra no mesmo componente. Depois ordeno os vértices e imprimo com a vírgula no final.
Como a varredura vai do menor para o maior vértice, os componentes já saem ordenados pelo menor elemento, que é o que a saída pede.

Vértices isolados não precisam de tratamento especial: a DFS começa neles e não encontra ninguém.

❌ O Que Não Funcionou
Primeira tentativa sem ordenar: imprimi os vértices na ordem em que a DFS os visitava. Passou no primeiro exemplo, mas deu Wrong Answer no segundo, porque o componente d,e,f saía em outra ordem (a DFS passava por e antes de d). Resolvi ordenando cada componente antes de imprimir.
Linha em branco no final: no começo eu só imprimia a linha em branco entre os casos, e não depois do último. Deu Presentation Error. O enunciado pede a linha em branco após todos os casos, inclusive o último.
Leitura com input(): cheguei a ler linha por linha, mas ficou frágil com espaços extras. Trocar por sys.stdin.read().split() deixou a leitura mais simples e segura.

📊 Análise de Complexidade

Tempo:
Por caso de teste, cada vértice é visitado uma vez (o vetor visited garante isso) e cada aresta é olhada duas vezes, uma de cada ponta, então a DFS custa O(V + E). A ordenação dos componentes soma no máximo O(V log V). No total, O(V + E + V log V) por caso. Como V ≤ 26, na prática o custo é pequeno, e o tempo total cresce linearmente com o número de casos N.

Espaço:
A lista de adjacência usa O(V + E), e o vetor de visitados e a pilha usam O(V). Total: O(V + E) por caso.

🔍 Corretude
Quando a DFS iniciada em s termina, todos os vértices alcançáveis a partir de s foram marcados, porque todo vizinho não visitado é marcado e empilhado, e a pilha só esvazia quando não sobra mais nada para explorar.
A DFS só anda por arestas, então só inclui vértices que realmente têm caminho até s.
O laço externo passa por todos os vértices e só abre uma busca em quem ainda não foi visitado. Por isso todo vértice cai em algum componente e nenhum cai em dois.
O vértice s que inicia cada busca é o menor ainda não visitado, então é o menor do seu componente. Isso garante a ordem entre as linhas. A ordenação interna garante a ordem dentro de cada linha.
Arestas repetidas ou laços (a a) não atrapalham, já que visited impede revisitar. Com E = 0, saem V componentes de um vértice cada.

🚀 O Que Poderia ser Melhorado
Union-Find: daria o mesmo resultado sem precisar da lista de adjacência. Agrupando os vértices pela raiz, varrendo de a a z, cada grupo já sairia ordenado e dispensaria o sort.
Organização do código: separar leitura, busca de componentes e formatação da saída em funções deixaria o código mais fácil de testar.
Validação da entrada: o código assume que as letras das arestas estão dentro do intervalo válido. Num contexto fora do juiz, valeria checar isso.
Complexidade: não dá para melhorar assintoticamente, já que só ler a entrada já custa Θ(E).

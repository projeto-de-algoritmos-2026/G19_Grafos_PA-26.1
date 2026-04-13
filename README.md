# G19_Grafos_PA-26.1

## Contexto

A direção de uma escola está planejando uma campanha de vacinação contra a gripe com o objetivo de reduzir a transmissão da doença entre os alunos. Para isso, utiliza dados de surtos anteriores nos quais, com base na análise da ordem dos sintomas e dos registros de interação, foram estimadas possíveis cadeias de transmissão entre os alunos. O objetivo é identificar possíveis grupos prioritários para vacinação, impedindo que a gripe se propague na escola.

## Solução com SCC

Com base nesses dados, a possível cadeia de transmissão é modelada como um grafo direcionado, no qual cada nó representa um aluno e uma aresta de A para B indica que o aluno A pode ter infectado o aluno B, considerando a ordem dos sintomas e os registros de contato.
Ao analisar esse grafo, são identificadas componentes fortemente conexas, que representam grupos de alunos entre os quais a doença pode circular por diferentes caminhos de contato. Essas componentes refletem situações em que há múltiplas possibilidades de transmissão entre os indivíduos, dificultando a identificação exata da origem da infecção.
Componentes maiores ou mais densamente conectadas indicam grupos com maior potencial de propagação interna, uma vez que uma infecção introduzida em qualquer indivíduo pode se espalhar rapidamente por todo o grupo.
Além disso, ao observar as conexões entre essas componentes, é possível identificar alunos que atuam como pontes entre diferentes grupos, contribuindo para a disseminação da doença entre partes distintas da rede.
Como há um número limitado de vacinas disponíveis, a escola busca priorizar sua aplicação de forma estratégica, focando nos grupos mais vulneráveis à propagação (componentes maiores), bem como nos indivíduos que conectam diferentes grupos, a fim de reduzir significativamente a disseminação da gripe com o uso eficiente dos recursos disponíveis.

## Implemtentação do SCC

Primeiramente, Para implementar o algoritmo de SCC, é necessário uma função de travessia de grafo em DFS, com uma lista que armazena um valor relacionada a fechada da função em cada nó, realizada pela função "obter_post_order_todas()".

Segundamente, será necessário obter o grafo reverso e realizar uma travessia de grafo em DFS nesse grafo. Para que seja possível obter os todos os componentes fortemente conectados e armazená-los em uma lista, de forma que a busca dfs não vaze para nós que não são do componente fortemente conectado em questão. Que será realizada pela função "obter_componentes()"

Depois disso, o algoritmo irá construir as arestas dos componentes a partir de um dicionário que permitirá identificar nós de componentes diferentes que possuem alguma conexão. "construirGrafoComponentes()"

Por fim, é chamada a função "scc()" que utilizará todas as funções acima e assim criar o grafo SCC.

## Vídeo

## Histórico de versão




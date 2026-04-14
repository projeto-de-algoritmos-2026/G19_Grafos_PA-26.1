# Grafos1_Identificação_de_Grupos_críticos_Epidemia

Número da Lista: 19  
Conteúdo da Disciplina: Grafos2

---

## Alunos

| Matrícula | Aluno |
|-----------|--------|
| 231033737 | Artur Mendonça Arruda|
| 231035464 | Lucas Mendonça Arruda |

---

## Sobre

O projeto consiste na análise da propagação da gripe em uma escola utilizando grafos direcionados e o algoritmo de componentes fortemente conexas (SCC). O objetivo é identificar grupos de alunos altamente conectados e possíveis pontos críticos de disseminação da doença.
Nesse modelo, cada nó representa um aluno e cada aresta representa uma possível relação de transmissão da gripe entre dois alunos, baseada em interações registradas e na ordem de sintomas observados.
A partir desse grafo, o algoritmo de SCC é aplicado para identificar grupos de alunos entre os quais a doença pode circular livremente. Esses grupos representam cenários de alta vulnerabilidade à propagação interna, onde uma infecção pode se espalhar rapidamente entre todos os membros do componente.
Além disso, ao analisar as conexões entre as componentes, é possível identificar alunos que atuam como pontes entre diferentes grupos, contribuindo para a disseminação da doença entre diferentes partes da rede escolar. Dessa forma, a campanha de vacinação pode ser planejada de maneira mais eficiente, priorizando grupos mais vulneráveis e nós estratégicos da rede.

## Vídeo

[Link Vídeo](https://www.youtube.com/watch?v=8AxDdP7bNuc)


## Screenshots

![Grafo Original](src/assets/grafoOriginal.png)

Ao executar o programa, é exibida inicialmente uma tela com o grafo original, onde cada nó representa um indivíduo.

Os nós são coloridos apenas para facilitar a visualização dos grupos que podem formar ciclos (componentes fortemente conectados), mas a estrutura ainda representa o grafo completo de interações.

![Grafo SCC](src/assets/grafoScc.png)

Em seguida, o sistema gera o grafo SCC.

Nessa etapa, o grafo é “resumido”, onde cada grupo de nós fortemente conectados é condensado em um único componente.

Isso facilita identificar grupos fechados de transmissão, ou seja, regiões onde a propagação da doença pode circular internamente com mais facilidade.


![Interface do sistema](src/assets/interface.png)

A interface apresenta um resumo da análise epidemiológica, contendo os grupos e os alunos que estão neles, respectivamente, além da prioridade de vacinação baseada nos source nodes do grafo.


## Instalação

Linguagem: Python  
Framework: Matplotlib, NetworkX (plot do grafo)

Pré-requisitos:
- Python 3.x
- pip

```bash
pip install matplotlib networkx
```

ou para ambiente virtual
```bash
python3 -m venv venv
source venv/bin/activate
venv\Scripts\activate
pip3 install -r requirements.txt
```
## Uso

Após instalar as dependências, execute:

```bash
python src/main.py
```

## Outros

### Implementação do SCC

Primeiramente, para implementar o algoritmo de SCC, é utilizada uma DFS para percorrer o grafo e registrar o tempo de finalização de cada nó por meio da função `obter_post_order_todas()`.

Em seguida, é construído o grafo reverso, no qual todas as arestas são invertidas, permitindo uma nova travessia em profundidade para identificar os componentes fortemente conexos sem vazamento entre grupos, realizada pela função `obter_componentes()`.

Depois disso, o algoritmo constrói o grafo de componentes, no qual cada SCC é representado como um nó, e as arestas representam conexões entre diferentes componentes, por meio da função `construirGrafoComponentes()`.

Por fim, a função `scc()` integra todas as etapas e retorna o grafo condensado de componentes fortemente conexas.


## Histórico de versão

| Versão | Data | Descrição | Autor | Revisor | Revisão |
|-----------|---------|--------------|----------|------------|------------|
| `v1.0` | 13/04/2026 | Estruturação inicial da README | [Artur Mendonça](https://github.com/ArtyMend07) e [Lucas Mendonça](https://github.com/lucasarruda9)| | |

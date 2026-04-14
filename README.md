# Grafos1_Identificação_de_Grupos_críticos_Epidemia

Número da Lista: 19  
Conteúdo da Disciplina: Componentes Fortemente Conexas (SCC)

---

## Alunos

| Matrícula | Aluno |
| 231033737 | Artur Mendonça Arruda|
| 231035464 | Lucas Mendonça Arruda |


---

## Sobre

O projeto consiste na análise da propagação da gripe em uma escola utilizando grafos direcionados e o algoritmo de componentes fortemente conexas (SCC). O objetivo é identificar grupos de alunos altamente conectados e possíveis pontos críticos de disseminação da doença.
Nesse modelo, cada nó representa um aluno e cada aresta representa uma possível relação de transmissão da gripe entre dois alunos, baseada em interações registradas e na ordem de sintomas observados.
A partir desse grafo, o algoritmo de SCC é aplicado para identificar grupos de alunos entre os quais a doença pode circular livremente. Esses grupos representam cenários de alta vulnerabilidade à propagação interna, onde uma infecção pode se espalhar rapidamente entre todos os membros do componente.
Além disso, ao analisar as conexões entre as componentes, é possível identificar alunos que atuam como pontes entre diferentes grupos, contribuindo para a disseminação da doença entre diferentes partes da rede escolar. Dessa forma, a campanha de vacinação pode ser planejada de maneira mais eficiente, priorizando grupos mais vulneráveis e nós estratégicos da rede.
---



## Vídeo

---

---


## Screenshots

...


---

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


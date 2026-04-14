from grafo import Grafo
#Função de DFS simples que adiciona o post dos nós visitados em uma lista  -  Auxiliar
def __dfs_visit_post_order(grafo, v, visitados, post_order):
    visitados.add(v)
    #Percorre a lista de adjacência do nó escolhido
    for vizinho in grafo.adj.get(v, []):
        if vizinho not in visitados:
            __dfs_visit_post_order(grafo, vizinho, visitados, post_order)
            
    #Assim que fechar as visitas, empilha os posts
    post_order.append(v)

#Função de DFS simples que adiciona cada nó em uma lista de componente (utilizada para o grafo reverso)    - Auxiliar
def __dfs_reverso(grafo, v, visitados, componente):
    visitados.add(v)
    componente.append(v)

    for vizinho in grafo.adj.get(v, []):
        if vizinho not in visitados:
            __dfs_reverso(grafo, vizinho, visitados, componente)


#Função que executa o DFS inteiro no grafo e retorna uma lista em ordem crescente do post
def obter_post_order_todas(grafo):
    visitados = set()
    post_order = []
    
    #Roda a dfs para todo nó que não foi visitado ainda (para pegar possíveis desconexos)
    for no in grafo.obter_nos():
        if no not in visitados:
            __dfs_visit_post_order(grafo, no, visitados, post_order)
            
    return post_order

#Função que retorna a lista de todos os componentes do grafo original
def obter_componentes(grafo_reverso, order):
    visitados = set()
    componentes = []

    #Para cada nó na lista de post order, realizar dfs no grafo reverso (reversed(order) é usado pois )
    for no in reversed(order):
        if no not in visitados:
            componente = [] #Lista que guarda todos os nós visitados (DFS) a partir do nó escolhido
            __dfs_reverso(grafo_reverso, no, visitados, componente)
            componentes.append(componente) 

    return componentes

#Função utilizada para saber as arestas de cada componente
def construirGrafoComponentes(grafo, lista_componentes):
    grafo_componentes = Grafo()
    mapeamento = {}
    arestas = set()
    #Pega a lista de componente e mapeia cada vétice do componente com o indíce dele (componente c1 = ['A','B'] -> 'A' = 0 e 'B' = 0)
    for i, componente in enumerate(lista_componentes):
        for no in componente:
            mapeamento[no] = i
    
    #Cria arestas entre componentes distintos a partir do grafo original
    for u in grafo.adj:
        for v in grafo.adj[u]:
            if mapeamento[u] != mapeamento[v]:
                arestas.add((mapeamento[u], mapeamento[v]))

    #Adiciona as arestas no grafo de componentes
    for u, v in arestas:
        grafo_componentes.adicionar_aresta(u, v)
    
    return grafo_componentes


def scc(grafo):
    reverso = grafo.obter_grafo_reverso() 
    post_order = obter_post_order_todas(grafo) #Primeiro passo: DFS contando os posts do grafo original
    lista_componentes = obter_componentes(reverso, post_order) #Segundo passo: Obter os componentes existentes a partir de uma DFS no grafo revero (do maior post)
    grafo_componentes = construirGrafoComponentes(grafo, lista_componentes) #Terceiro passo: Construir as novas arestas do grafo de componentes
    return grafo_componentes, lista_componentes


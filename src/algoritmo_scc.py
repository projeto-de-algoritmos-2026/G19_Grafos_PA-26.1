def __dfs_visit_post_order(grafo, v, visitados, post_order):
    # Passo 1/2 do algoritmo de SCC: fazer a travessia DFS normal
    visitados.add(v)
    
    # percorre a lista de quem v aponta
    for vizinho in grafo.adj.get(v, []):
        if vizinho not in visitados:
            dfs_visit_post_order(grafo, vizinho, visitados, post_order)
            
    # assim que fechar as visitas, empilha os posts (DFS Numbering)
    post_order.append(v)

def obter_post_order_todas(grafo):
    visitados = set()
    post_order = []
    
    # Roda a dfs para todo nó que não foi visitado ainda
    for no in grafo.obter_nos():
        if no not in visitados:
            dfs_visit_post_order(grafo, no, visitados, post_order)
            
    return post_order

def dfs_reverso(grafo, v, visitados, componente):
    visitados.add(v)
    componente.append(v)

    for vizinho in grafo.adj.get(v, []):
        if vizinho not in visitados:
            dfs_reverso(grafo, vizinho, visitados, componente)


def obter_componentes(grafo_reverso, order):
    visitados = set()
    componentes = []

    for no in reversed(order):
        if no not in visitados:
            componente = []
            dfs_reverso(grafo_reverso, no, visitados, componente)
            componentes.append(componente)

    return componentes
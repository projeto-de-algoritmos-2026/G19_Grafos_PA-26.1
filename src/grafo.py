class Grafo:
    def __init__(self):
        # usando um dicionario pra fazer a lista de adjacencia na mao
        self.adj = {}
    
    def adicionar_aresta(self, u, v):
        # garante que os nós existem no dicionario
        if u not in self.adj:
            self.adj[u] = []
        if v not in self.adj:
            self.adj[v] = []
            
        # é um grafo direcionado, então a aresta sai de u e vai para v
        self.adj[u].append(v)

    def obter_grafo_reverso(self):
        # passo 2 do SCC, onde inverte-se a direção de todas as setas.
        g_rev = Grafo()
        for u in self.adj:
            for v in self.adj[u]:
                # se original é u -> v, o reverso é v -> u
                g_rev.adicionar_aresta(v, u)
            
            # garantir que nós sem saida no original ainda existam no reverso
            if u not in g_rev.adj:
                g_rev.adj[u] = []
                
        return g_rev

    def obter_nos(self):
        return list(self.adj.keys())

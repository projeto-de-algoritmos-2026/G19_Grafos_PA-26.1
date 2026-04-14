import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.widgets import Button
import networkx as nx  # apenas visualização

from grafo import Grafo
from algoritmo_scc import scc, obter_post_order_todas, obter_componentes

PALETA   = ['#FF4560', '#00B4D8', '#06D6A0', '#FFB703', '#9B5DE5']
DARK_BG  = '#080c14'
PANEL_BG = '#0d1626'

ESPACO_ENTRE_ZONAS = 9.0
SPREAD_INTERNO     = 2.4


def montar_grafo():
    g = Grafo()

    contatos = [
        ('Aguiar', 'Bruna'), ('Bruna', 'Cardoso'), ('Cardoso', 'Dulce'), ('Dulce', 'Aguiar'),
        ('Aguiar', 'Cardoso'), ('Bruna', 'Dulce'),
        ('Cardoso', 'Enzo'),

        ('Enzo', 'Fabiana'), ('Fabiana', 'Gustavo'), ('Gustavo', 'Helena'),
        ('Helena', 'Ivan'), ('Ivan', 'Enzo'), ('Fabiana', 'Ivan'),
        ('Helena', 'Jorge'),

        ('Jorge', 'Karen'), ('Karen', 'Lucas'), ('Lucas', 'Marcia'),
        ('Marcia', 'Luan'), ('Luan', 'Jorge'), ('Karen', 'Luan'), ('Lucas', 'Marcia'),
        ('Lucas', 'Orlando'),

        ('Orlando', 'Patricia'), ('Patricia', 'Pedro'), ('Pedro', 'Renata'),
        ('Renata', 'Silvio'), ('Silvio', 'Orlando'), ('Patricia', 'Silvio'), ('Pedro', 'Renata'),
        ('Renata', 'Talia'),

        ('Talia', 'Benício'), ('Benício', 'Vera'), ('Vera', 'Walter'),
        ('Walter', 'Talia'), ('Benício', 'Walter'), ('Vera', 'Talia'),
    ]

    for u, v in contatos:
        g.adicionar_aresta(u, v)

    return g, contatos


def imprimir_relatorio(bolhas, total_nos):
    print('\n=== Sistema de Vigilância Epidemiológica Escolar ===')
    print(f'Alunos monitorados: {total_nos}')
    print(f'Bolhas identificadas: {len(bolhas)}\n')

    for i, b in enumerate(bolhas):
        print(f'  Bolha {i + 1}: {", ".join(b)}')

    print('======================================================\n')


def imprimir_prioridades(grafo_scc, bolhas):
    print("=== Prioridade de Vacinação ===")

    indegree = {no: 0 for no in grafo_scc.adj}

    for u in grafo_scc.adj:
        for v in grafo_scc.adj[u]:
            indegree[v] += 1

    sources = [no for no in indegree if indegree[no] == 0]

    print("\nFocos de Contágio Prioritários:\n")

    for comp_id in sources:
        pessoas = bolhas[comp_id]
        print(f"Bolha {comp_id} ({len(pessoas)} alunos): {', '.join(pessoas)}")

    print("\n==============================\n")


def layout_em_clusters(nos_por_grupo, n_grupos, G_vis):
    pos = {}

    for i in range(n_grupos):
        cx = i * ESPACO_ENTRE_ZONAS - (n_grupos - 1) * ESPACO_ENTRE_ZONAS / 2
        nos = nos_por_grupo[i]

        if len(nos) == 1:
            pos[nos[0]] = (cx, 0.0)
            continue

        sub_pos = nx.spring_layout(G_vis.subgraph(nos), seed=42)

        for no, (x, y) in sub_pos.items():
            pos[no] = (cx + x * SPREAD_INTERNO, y * SPREAD_INTERNO)

    return pos


def desenhar_grafo(contatos, bolhas):
    G_vis = nx.DiGraph()
    for u, v in contatos:
        G_vis.add_edge(u, v)

    cores_nos = {}
    grupo_de = {}
    nos_por_grupo = {i: [] for i in range(len(bolhas))}

    for i, bolha in enumerate(bolhas):
        for p in bolha:
            cores_nos[p] = PALETA[i % len(PALETA)]
            grupo_de[p] = i
            nos_por_grupo[i].append(p)

    pos = layout_em_clusters(nos_por_grupo, len(bolhas), G_vis)

    fig, ax = plt.subplots(figsize=(18, 8))
    ax.set_facecolor(DARK_BG)
    ax.axis('off')

    nx.draw(
        G_vis,
        pos,
        with_labels=True,
        node_color=[cores_nos[n] for n in G_vis.nodes()],
        node_size=1500,
        font_size=8
    )

    plt.show()

def desenhar_scc(grafo_scc):
    import networkx as nx
    import matplotlib.pyplot as plt

    G = nx.DiGraph()

    for u in grafo_scc.adj:
        for v in grafo_scc.adj[u]:
            G.add_edge(u, v)

    pos = nx.spring_layout(G, seed=42)

    plt.figure(figsize=(10, 6))
    plt.title("Grafo Condensado (SCC)")

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=2000,
        node_color="orange",
        font_size=10,
        arrows=True
    )

    plt.show()

def main():
    g, contatos = montar_grafo()

    grafo_scc, bolhas = scc(g)


    imprimir_relatorio(bolhas, len(g.obter_nos()))
    imprimir_prioridades(grafo_scc, bolhas)

    desenhar_grafo(contatos, bolhas)
    #novo grafo SCC separado
    desenhar_scc(grafo_scc)

if __name__ == '__main__':
    main()
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.widgets import Button
import networkx as nx #Apenas interface do grafo
from grafo import Grafo
from algoritmo_scc import obter_post_order_todas, obter_componentes

PALETA   = ['#FF4560', '#00B4D8', '#06D6A0', '#FFB703', '#9B5DE5']
DARK_BG  = '#080c14'
PANEL_BG = '#0d1626'
NOMES_ZONAS = ['Zona Norte', 'Zona Leste', 'Centro', 'Zona Oeste', 'Zona Sul']

ESPACO_ENTRE_ZONAS = 9.0
SPREAD_INTERNO     = 2.4


def montar_grafo():
    g = Grafo()

    # cada no representa um individuo rastreado em uma zona urbana
    # cada aresta A->B indica contato estreito notificado pelos agentes de saude
    contatos = [
        # Zona Norte
        ('Aguiar', 'Bruna'), ('Bruna', 'Cardoso'), ('Cardoso', 'Dulce'), ('Dulce', 'Aguiar'),
        ('Aguiar', 'Cardoso'), ('Bruna', 'Dulce'),

        ('Cardoso', 'Enzo'),  # ponte Norte -> Leste

        # Zona Leste
        ('Enzo', 'Fabiana'), ('Fabiana', 'Gustavo'), ('Gustavo', 'Helena'),
        ('Helena', 'Ivan'), ('Ivan', 'Enzo'), ('Fabiana', 'Ivan'),

        ('Helena', 'Jorge'),  # ponte Leste -> Centro

        # Centro
        ('Jorge', 'Karen'), ('Karen', 'Lucas'), ('Lucas', 'Marcia'),
        ('Marcia', 'Nilton'), ('Nilton', 'Jorge'), ('Karen', 'Nilton'), ('Lucas', 'Marcia'),

        ('Lucas', 'Orlando'),  # ponte Centro -> Oeste

        # Zona Oeste
        ('Orlando', 'Patricia'), ('Patricia', 'Quintino'), ('Quintino', 'Renata'),
        ('Renata', 'Silvio'), ('Silvio', 'Orlando'), ('Patricia', 'Silvio'), ('Quintino', 'Renata'),

        ('Renata', 'Talia'),  # ponte Oeste -> Sul

        # Zona Sul
        ('Talia', 'Ulisses'), ('Ulisses', 'Vera'), ('Vera', 'Walter'),
        ('Walter', 'Talia'), ('Ulisses', 'Walter'), ('Vera', 'Talia'),
    ]

    for u, v in contatos:
        g.adicionar_aresta(u, v)
    return g, contatos


def calcular_bolhas(g):
    post_order = obter_post_order_todas(g)
    return obter_componentes(g.obter_grafo_reverso(), post_order)


def imprimir_relatorio(bolhas, total_nos):
    print('\n=== Sistema de Vigilancia Epidemiologica Municipal ===')
    print(f'Individuos monitorados : {total_nos}')
    print(f'Focos identificados    : {len(bolhas)}\n')

    for i, b in enumerate(bolhas):
        zona = NOMES_ZONAS[i] if i < len(NOMES_ZONAS) else f'Zona {i+1}'
        print(f'  [{zona}] {len(b)} pessoas: {", ".join(b)}')

    print('======================================================\n')


def layout_em_clusters(nos_por_grupo, n_grupos, G_vis):
    pos = {}

    for i in range(n_grupos):
        cx  = i * ESPACO_ENTRE_ZONAS - (n_grupos - 1) * ESPACO_ENTRE_ZONAS / 2
        nos = nos_por_grupo[i]

        if len(nos) == 1:
            pos[nos[0]] = (cx, 0.0)
            continue

        seed_val = abs(hash(frozenset(nos))) % 10000
        sub_pos  = nx.spring_layout(G_vis.subgraph(nos), seed=seed_val, k=5.0, iterations=150)

        xs = [v[0] for v in sub_pos.values()]
        ys = [v[1] for v in sub_pos.values()]
        mx = sum(xs) / len(xs)
        my = sum(ys) / len(ys)

        for no, (x, y) in sub_pos.items():
            pos[no] = (cx + (x - mx) * SPREAD_INTERNO, (y - my) * SPREAD_INTERNO)

    return pos


def desenhar(g, contatos, bolhas):
    G_vis = nx.DiGraph()
    for u, v in contatos:
        G_vis.add_edge(u, v)

    cores_nos     = {}
    grupo_de      = {}
    nos_por_grupo = {i: [] for i in range(len(bolhas))}

    for i, bolha in enumerate(bolhas):
        for p in bolha:
            cores_nos[p] = PALETA[i % len(PALETA)]
            grupo_de[p]  = i
            nos_por_grupo[i].append(p)

    pos         = layout_em_clusters(nos_por_grupo, len(bolhas), G_vis)
    lista_cores = [cores_nos[n] for n in G_vis.nodes()]
    arestas_set = set(G_vis.edges())

    all_x = [pos[n][0] for n in G_vis.nodes()]
    all_y = [pos[n][1] for n in G_vis.nodes()]
    xlim  = (min(all_x) - 2.5, max(all_x) + 2.5)
    ylim  = (min(all_y) - 3.5, max(all_y) + 3.5)

    fig = plt.figure(figsize=(22, 10), facecolor=DARK_BG)
    fig.patch.set_facecolor(DARK_BG)
    ax  = fig.add_axes([0.01, 0.01, 0.78, 0.98])
    ax.set_facecolor(DARK_BG)
    ax.axis('off')

    def renderizar(destaque=None):
        ax.clear()
        ax.set_facecolor(DARK_BG)
        ax.axis('off')
        ax.set_xlim(xlim)
        ax.set_ylim(ylim)

        dim = 0.06
        node_alpha    = [1.0 if (destaque is None or grupo_de[n] == destaque) else dim for n in G_vis.nodes()]
        border_colors = [cores_nos[n] if (destaque is None or grupo_de[n] == destaque) else '#222' for n in G_vis.nodes()]

        nx.draw_networkx_nodes(G_vis, pos, ax=ax,
            node_color=lista_cores, node_size=1800,
            alpha=node_alpha, edgecolors=border_colors, linewidths=2.0)

        for n, (x, y) in pos.items():
            a = 1.0 if (destaque is None or grupo_de[n] == destaque) else 0.06
            ax.text(x, y, n, ha='center', va='center',
                    fontsize=7.5, fontweight='bold', color='white', alpha=a, zorder=5)

        for u, v in G_vis.edges():
            a_e      = 0.80 if (destaque is None or grupo_de[u] == destaque) else 0.03
            is_intra = grupo_de[u] == grupo_de[v]
            cor      = cores_nos[u]

            if is_intra:
                # espelha curvatura nos pares bidirecionais pra nao sobrepor
                rad = (0.4 if u < v else -0.4) if (v, u) in arestas_set else 0.25
            else:
                # inter-zona: arco alto que escala com a distancia, passa acima de todos os nos
                rad = 0.55 + abs(grupo_de[u] - grupo_de[v]) * 0.08

            nx.draw_networkx_edges(G_vis, pos, edgelist=[(u, v)], ax=ax,
                edge_color=cor, alpha=a_e if is_intra else a_e * 0.55,
                width=2.0 if is_intra else 1.1,
                arrows=True, arrowsize=18,
                connectionstyle=f'arc3,rad={rad}',
                min_source_margin=28, min_target_margin=28,
                style='solid' if is_intra else 'dashed')

        for i, nos in nos_por_grupo.items():
            xs_c = [pos[n][0] for n in nos]
            ys_c = [pos[n][1] for n in nos]
            lx   = sum(xs_c) / len(xs_c)
            ly   = max(ys_c) + 0.7
            a_z  = 1.0 if (destaque is None or destaque == i) else 0.07
            ax.text(lx, ly, NOMES_ZONAS[i] if i < len(NOMES_ZONAS) else f'Zona {i+1}',
                    ha='center', va='bottom', fontsize=9.5, fontweight='bold',
                    color=PALETA[i % len(PALETA)], alpha=a_z, zorder=6)

        legenda = [mpatches.Patch(color=PALETA[i], label=NOMES_ZONAS[i]) for i in range(len(bolhas))]
        ax.legend(handles=legenda, loc='lower left', framealpha=0.18,
                  labelcolor='white', facecolor=PANEL_BG, edgecolor='#222',
                  fontsize=9, title='Zonas Epidemicas', title_fontsize=9.5)

        fig.canvas.draw_idle()

    renderizar()

    ax_panel = fig.add_axes([0.805, 0.0, 0.195, 1.0], facecolor=PANEL_BG)
    ax_panel.axis('off')
    ax_panel.text(0.5, 0.97, 'Focos de Transmissao', ha='center', va='top',
                  color='white', fontsize=10, fontweight='bold', transform=ax_panel.transAxes)

    botoes = []
    gaps, base_y = 0.11, 0.85

    for i in range(len(bolhas)):
        zona = NOMES_ZONAS[i] if i < len(NOMES_ZONAS) else f'Zona {i+1}'
        bx   = fig.add_axes([0.815, base_y - i * gaps, 0.165, 0.075])
        btn  = Button(bx, zona, color=PALETA[i % len(PALETA)], hovercolor='#ffffff')
        btn.label.set_fontsize(8.5)
        btn.label.set_fontweight('bold')
        btn.label.set_color(DARK_BG)

        def make_cb(idx):
            def _fn(_): renderizar(destaque=idx)
            return _fn

        btn.on_clicked(make_cb(i))
        botoes.append(btn)

    ax_todos  = fig.add_axes([0.815, base_y - len(bolhas) * gaps, 0.165, 0.075])
    btn_todos = Button(ax_todos, 'Visao Geral', color='#1c2a45', hovercolor='#2d4070')
    btn_todos.label.set_color('white')
    btn_todos.label.set_fontsize(8.5)
    btn_todos.on_clicked(lambda _: renderizar())
    botoes.append(btn_todos)

    plt.show()


def main():
    g, contatos = montar_grafo()
    bolhas      = calcular_bolhas(g)
    imprimir_relatorio(bolhas, len(g.obter_nos()))
    desenhar(g, contatos, bolhas)


if __name__ == '__main__':
    main()

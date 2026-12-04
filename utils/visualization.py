"""Network plotting helper using NetworkX and Matplotlib."""
from __future__ import annotations
import matplotlib.pyplot as plt
import networkx as nx

def graph_figure(graph: dict, route: list[str] | None = None):
    network = nx.Graph()
    for u, edges in graph.items():
        for v, weight in edges.items():
            if not network.has_edge(u,v): network.add_edge(u,v,weight=weight)
    positions = nx.spring_layout(network, seed=17, k=1.1)
    fig, ax = plt.subplots(figsize=(9, 5))
    nx.draw_networkx_edges(network, positions, ax=ax, edge_color="#cbd5e1", width=1.5)
    if route and len(route)>1:
        route_edges=list(zip(route, route[1:])); nx.draw_networkx_edges(network,positions,edgelist=route_edges,ax=ax,edge_color="#2563eb",width=3)
    nx.draw_networkx_nodes(network,positions,ax=ax,node_color="#dbeafe",edgecolors="#1e3a8a",node_size=1250)
    nx.draw_networkx_labels(network,positions,ax=ax,font_size=8,font_weight="bold")
    nx.draw_networkx_edge_labels(network,positions,edge_labels=nx.get_edge_attributes(network,"weight"),ax=ax,font_size=7)
    ax.set_axis_off(); fig.tight_layout(); return fig

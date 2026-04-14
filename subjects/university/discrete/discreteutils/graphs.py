"""
graphs.py -- Graph theory utilities for MATH 223.

Covers: graph definitions, subgraphs, walks/paths/connectivity, trees,
        graph colouring, planar graphs (Euler's formula).

Uses networkx for core graph operations and matplotlib for drawing.
"""

import math
import itertools
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx


# ---------------------------------------------------------------------------
# Graph construction helpers
# ---------------------------------------------------------------------------

def make_graph(vertices: list, edges: list[tuple]) -> nx.Graph:
    """Create a networkx Graph from a vertex list and edge list."""
    G = nx.Graph()
    G.add_nodes_from(vertices)
    G.add_edges_from(edges)
    return G


def draw_graph(G: nx.Graph, pos=None, ax=None, figsize=(7, 6),
               title='Graph', node_color='#3498db', edge_color='#2c3e50',
               node_size=800, highlight_edges=None, highlight_color='#e74c3c',
               labels=None):
    """
    Draw a networkx Graph using matplotlib.

    Parameters
    ----------
    G : networkx Graph
    pos : dict mapping node to (x, y), default circular layout
    highlight_edges : list of edges to draw in a different color (e.g. a walk)
    labels : dict mapping node -> label string (default: node name)
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    if pos is None:
        pos = nx.spring_layout(G, seed=42)

    if labels is None:
        labels = {v: str(v) for v in G.nodes()}

    # Separate highlighted and normal edges
    all_edges = list(G.edges())
    if highlight_edges:
        highlight_set = set(map(frozenset, highlight_edges))
        normal_edges = [e for e in all_edges if frozenset(e) not in highlight_set]
        h_edges = [e for e in all_edges if frozenset(e) in highlight_set]
    else:
        normal_edges = all_edges
        h_edges = []

    nx.draw_networkx_edges(G, pos, edgelist=normal_edges, ax=ax,
                            edge_color=edge_color, width=2)
    if h_edges:
        nx.draw_networkx_edges(G, pos, edgelist=h_edges, ax=ax,
                                edge_color=highlight_color, width=3.5)

    nx.draw_networkx_nodes(G, pos, ax=ax, node_color=node_color,
                            node_size=node_size)
    nx.draw_networkx_labels(G, pos, labels=labels, ax=ax,
                             font_color='white', font_size=11, font_weight='bold')

    ax.set_title(title, fontsize=12, fontweight='bold')
    ax.axis('off')

    if created:
        return fig, ax


def graph_info(G: nx.Graph) -> dict:
    """
    Return basic graph properties.
    """
    return {
        'vertices': list(G.nodes()),
        'edges': list(G.edges()),
        'order': G.number_of_nodes(),
        'size': G.number_of_edges(),
        'degree_sequence': sorted([d for _, d in G.degree()], reverse=True),
        'is_connected': nx.is_connected(G),
        'is_tree': nx.is_tree(G),
    }


# ---------------------------------------------------------------------------
# Special graphs
# ---------------------------------------------------------------------------

def complete_graph(n: int) -> nx.Graph:
    """Return K_n."""
    return nx.complete_graph(n)


def cycle_graph(n: int) -> nx.Graph:
    """Return C_n."""
    return nx.cycle_graph(n)


def path_graph(n: int) -> nx.Graph:
    """Return P_n (path on n vertices)."""
    return nx.path_graph(n)


def complete_bipartite_graph(m: int, n: int) -> nx.Graph:
    """Return K_{m,n}."""
    return nx.complete_bipartite_graph(m, n)


def petersen_graph() -> nx.Graph:
    """Return the Petersen graph."""
    return nx.petersen_graph()


# ---------------------------------------------------------------------------
# Walks and paths
# ---------------------------------------------------------------------------

def walk_length(walk: list) -> int:
    """Return the length (number of edges) of a walk."""
    return len(walk) - 1


def is_walk(G: nx.Graph, walk: list) -> bool:
    """Return True if walk is a valid walk in G."""
    return all(G.has_edge(walk[i], walk[i+1]) for i in range(len(walk)-1))


def is_path(G: nx.Graph, walk: list) -> bool:
    """Return True if walk is a path (no repeated vertices)."""
    return is_walk(G, walk) and len(walk) == len(set(walk))


def is_cycle_walk(G: nx.Graph, walk: list) -> bool:
    """Return True if walk is a cycle (first=last, no other repeats, length >= 3)."""
    if len(walk) < 4:
        return False
    return (walk[0] == walk[-1] and
            is_walk(G, walk) and
            len(set(walk[:-1])) == len(walk) - 1)


def draw_walk(G: nx.Graph, walk: list, pos=None, ax=None, figsize=(7, 6)):
    """
    Draw a graph with a highlighted walk.
    """
    walk_edges = list(zip(walk[:-1], walk[1:]))
    return draw_graph(G, pos=pos, ax=ax, figsize=figsize,
                      title=f'Walk: {" -> ".join(str(v) for v in walk)}\nLength = {walk_length(walk)}',
                      highlight_edges=walk_edges)


# ---------------------------------------------------------------------------
# Trees
# ---------------------------------------------------------------------------

def draw_spanning_tree(G: nx.Graph, pos=None, ax=None, figsize=(8, 6)):
    """
    Draw G with a spanning tree highlighted.
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    if pos is None:
        pos = nx.spring_layout(G, seed=42)

    T = nx.minimum_spanning_tree(G)
    tree_edges = list(T.edges())
    non_tree_edges = [e for e in G.edges() if frozenset(e) not in
                      set(map(frozenset, tree_edges))]

    nx.draw_networkx_edges(G, pos, edgelist=non_tree_edges, ax=ax,
                            edge_color='#bdc3c7', width=1.5, style='dashed')
    nx.draw_networkx_edges(G, pos, edgelist=tree_edges, ax=ax,
                            edge_color='#27ae60', width=3)
    nx.draw_networkx_nodes(G, pos, ax=ax, node_color='#3498db', node_size=700)
    nx.draw_networkx_labels(G, pos, ax=ax, font_color='white', font_size=11, font_weight='bold')

    ax.set_title(f'Spanning Tree (green) of G\n'
                 f'Tree edges: {len(tree_edges)}, Non-tree edges: {len(non_tree_edges)}',
                 fontsize=11, fontweight='bold')
    ax.axis('off')

    if created:
        return fig, ax


def draw_rooted_tree(T: nx.Graph, root=None, ax=None, figsize=(8, 7), title='Rooted Tree'):
    """
    Draw a tree with hierarchical layout rooted at the given node.
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    if root is None:
        root = list(T.nodes())[0]

    pos = nx.drawing.nx_agraph.graphviz_layout(T, prog='dot', root=root) \
        if nx.is_tree(T) else nx.spring_layout(T, seed=42)

    nx.draw_networkx_edges(T, pos, ax=ax, edge_color='#2c3e50', width=2)
    nx.draw_networkx_nodes(T, pos, ax=ax, node_color='#9b59b6', node_size=700)
    nx.draw_networkx_labels(T, pos, ax=ax, font_color='white', font_size=11, font_weight='bold')

    ax.set_title(title, fontsize=12, fontweight='bold')
    ax.axis('off')

    if created:
        return fig, ax


# ---------------------------------------------------------------------------
# Graph colouring
# ---------------------------------------------------------------------------

def greedy_coloring(G: nx.Graph, strategy: str = 'largest_first') -> dict:
    """
    Return a greedy vertex colouring {node: color_int}.
    """
    return nx.coloring.greedy_color(G, strategy=strategy)


def chromatic_number_brute(G: nx.Graph) -> int:
    """
    Compute the exact chromatic number by trying k=1,2,... until a proper k-colouring is found.
    Only feasible for small graphs.
    """
    n = G.number_of_nodes()
    nodes = list(G.nodes())
    for k in range(1, n + 1):
        for coloring_tuple in itertools.product(range(k), repeat=n):
            coloring = dict(zip(nodes, coloring_tuple))
            if all(coloring[u] != coloring[v] for u, v in G.edges()):
                return k
    return n


def draw_colored_graph(G: nx.Graph, coloring: dict = None, pos=None,
                        ax=None, figsize=(7, 6), title=None):
    """
    Draw G with vertices colored according to coloring dict.
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    if coloring is None:
        coloring = greedy_coloring(G)

    if pos is None:
        pos = nx.spring_layout(G, seed=42)

    k = max(coloring.values()) + 1
    palette = plt.cm.tab10(np.linspace(0, 0.9, max(k, 3)))
    node_colors = [palette[coloring[v]] for v in G.nodes()]

    nx.draw_networkx_edges(G, pos, ax=ax, edge_color='#2c3e50', width=2)
    nx.draw_networkx_nodes(G, pos, ax=ax, node_color=node_colors, node_size=800)
    nx.draw_networkx_labels(G, pos, ax=ax, font_color='white', font_size=11, font_weight='bold')

    if title is None:
        title = f'Graph Colouring ({k} colors used)'
    ax.set_title(title, fontsize=12, fontweight='bold')
    ax.axis('off')

    # Legend
    for color_idx in range(k):
        ax.scatter([], [], s=100, c=[palette[color_idx]], label=f'Color {color_idx+1}')
    ax.legend(fontsize=10, loc='best')

    if created:
        return fig, ax


# ---------------------------------------------------------------------------
# Planar graphs and Euler's formula
# ---------------------------------------------------------------------------

def euler_formula_check(V: int, E: int, F: int) -> bool:
    """
    Check Euler's formula for planar graphs: V - E + F = 2.
    """
    return V - E + F == 2


def planar_info(G: nx.Graph) -> dict:
    """
    Return planarity info for a graph.
    """
    is_planar, embedding = nx.check_planarity(G)
    V = G.number_of_nodes()
    E = G.number_of_edges()
    # For planar graphs, F = E - V + 2 (Euler's formula)
    F = E - V + 2 if is_planar else None
    return {
        'is_planar': is_planar,
        'V': V,
        'E': E,
        'F': F,
        'V - E + F': (V - E + F) if F is not None else None,
    }


def draw_planar_embedding(G: nx.Graph, ax=None, figsize=(7, 6), title=None):
    """
    Draw a planar embedding of G if it is planar.
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    is_planar, embedding = nx.check_planarity(G)
    if not is_planar:
        ax.text(0.5, 0.5, 'Graph is NOT planar\n(contains K5 or K3,3 minor)',
                ha='center', va='center', fontsize=14, color='#e74c3c',
                transform=ax.transAxes)
        ax.set_title('Non-Planar Graph', fontsize=12, fontweight='bold')
        ax.axis('off')
        if created:
            return fig, ax

    pos = nx.planar_layout(G)
    info = planar_info(G)

    nx.draw_networkx_edges(G, pos, ax=ax, edge_color='#2c3e50', width=2)
    nx.draw_networkx_nodes(G, pos, ax=ax, node_color='#3498db', node_size=700)
    nx.draw_networkx_labels(G, pos, ax=ax, font_color='white', font_size=11, font_weight='bold')

    if title is None:
        title = (f'Planar Embedding  |  V={info["V"]}, E={info["E"]}, F={info["F"]}\n'
                 f'Euler: V - E + F = {info["V"]} - {info["E"]} + {info["F"]} = {info["V - E + F"]}')
    ax.set_title(title, fontsize=11, fontweight='bold')
    ax.axis('off')

    if created:
        return fig, ax

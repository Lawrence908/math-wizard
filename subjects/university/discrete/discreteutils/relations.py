"""
relations.py -- Relations, equivalence relations, partitions, and partially ordered sets.

Covers MATH 223 Sections 14-16 (relations) and 54-55 (posets).
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch


# ---------------------------------------------------------------------------
# Relation matrix
# ---------------------------------------------------------------------------

def relation_matrix(elements: list, pairs: list[tuple]) -> np.ndarray:
    """
    Build the 0/1 adjacency matrix for a relation R on a set.

    Parameters
    ----------
    elements : list -- ordered list of set elements
    pairs : list of (a, b) tuples in R

    Returns
    -------
    numpy array M where M[i][j] = 1 iff (elements[i], elements[j]) in R
    """
    n = len(elements)
    idx = {e: i for i, e in enumerate(elements)}
    M = np.zeros((n, n), dtype=int)
    for a, b in pairs:
        if a in idx and b in idx:
            M[idx[a]][idx[b]] = 1
    return M


def draw_relation_matrix(elements: list, pairs: list[tuple],
                          ax=None, figsize=(6, 6), title='Relation Matrix'):
    """
    Draw the relation matrix as a heatmap.
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    M = relation_matrix(elements, pairs)
    n = len(elements)

    ax.imshow(M, cmap='Blues', vmin=0, vmax=1, aspect='equal')
    ax.set_xticks(range(n))
    ax.set_yticks(range(n))
    ax.set_xticklabels([str(e) for e in elements], fontsize=11)
    ax.set_yticklabels([str(e) for e in elements], fontsize=11)
    ax.set_xlabel('y', fontsize=12)
    ax.set_ylabel('x', fontsize=12)
    ax.set_title(title, fontsize=12, fontweight='bold')

    for i in range(n):
        for j in range(n):
            ax.text(j, i, str(M[i][j]), ha='center', va='center',
                    fontsize=13, fontweight='bold',
                    color='white' if M[i][j] else '#2c3e50')

    if created:
        return fig, ax


def draw_relation_digraph(elements: list, pairs: list[tuple],
                           ax=None, figsize=(7, 7), title='Relation Digraph'):
    """
    Draw a relation as a directed graph (digraph) on a circle layout.
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    n = len(elements)
    angles = np.linspace(0, 2 * np.pi, n, endpoint=False)
    pos = {e: (np.cos(a), np.sin(a)) for e, a in zip(elements, angles)}

    # Draw nodes
    for e, (x, y) in pos.items():
        circle = plt.Circle((x, y), 0.12, color='#3498db', zorder=3)
        ax.add_patch(circle)
        ax.text(x * 1.25, y * 1.25, str(e), ha='center', va='center',
                fontsize=13, fontweight='bold')

    # Draw edges
    for a, b in pairs:
        xa, ya = pos[a]
        xb, yb = pos[b]
        if a == b:
            # Self-loop
            loop = mpatches.Arc((xa + 0.15, ya + 0.15), 0.25, 0.25,
                                  angle=45, theta1=0, theta2=300,
                                  color='#e74c3c', linewidth=1.8, zorder=2)
            ax.add_patch(loop)
        else:
            ax.annotate('', xy=(xb, yb), xytext=(xa, ya),
                        arrowprops=dict(arrowstyle='->', color='#e74c3c',
                                        lw=1.8, connectionstyle='arc3,rad=0.15'),
                        zorder=2)

    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.6, 1.6)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(title, fontsize=12, fontweight='bold')

    if created:
        return fig, ax


# ---------------------------------------------------------------------------
# Relation properties
# ---------------------------------------------------------------------------

def check_reflexive(elements: list, pairs: list[tuple]) -> bool:
    """True if (a, a) in R for all a in elements."""
    pair_set = set(pairs)
    return all((e, e) in pair_set for e in elements)


def check_symmetric(pairs: list[tuple]) -> bool:
    """True if (a, b) in R implies (b, a) in R."""
    pair_set = set(pairs)
    return all((b, a) in pair_set for a, b in pairs)


def check_transitive(pairs: list[tuple]) -> bool:
    """True if (a,b) and (b,c) in R implies (a,c) in R."""
    pair_set = set(pairs)
    for a, b in pairs:
        for c in [d for (x, d) in pairs if x == b]:
            if (a, c) not in pair_set:
                return False
    return True


def check_antisymmetric(pairs: list[tuple]) -> bool:
    """True if (a,b) and (b,a) in R implies a == b."""
    pair_set = set(pairs)
    for a, b in pairs:
        if a != b and (b, a) in pair_set:
            return False
    return True


def relation_properties(elements: list, pairs: list[tuple]) -> dict:
    """
    Return a dict of boolean properties for the relation.
    Keys: reflexive, symmetric, transitive, antisymmetric, equivalence_relation, partial_order
    """
    ref = check_reflexive(elements, pairs)
    sym = check_symmetric(pairs)
    trans = check_transitive(pairs)
    antisym = check_antisymmetric(pairs)
    return {
        'reflexive': ref,
        'symmetric': sym,
        'transitive': trans,
        'antisymmetric': antisym,
        'equivalence_relation': ref and sym and trans,
        'partial_order': ref and antisym and trans,
    }


# ---------------------------------------------------------------------------
# Equivalence classes and partitions
# ---------------------------------------------------------------------------

def equivalence_classes(elements: list, pairs: list[tuple]) -> dict:
    """
    Compute equivalence classes for an equivalence relation.

    Returns dict mapping representative -> frozenset of class members.
    """
    pair_set = set(pairs)
    classes = {}
    assigned = {}

    for e in elements:
        if e in assigned:
            continue
        cls = frozenset(b for a, b in pair_set if a == e)
        cls = cls | {e}
        rep = min(cls, key=str)
        classes[rep] = cls
        for m in cls:
            assigned[m] = rep

    return classes


def draw_partition(elements: list, classes: dict,
                   ax=None, figsize=(10, 4), title='Equivalence Classes'):
    """
    Draw equivalence classes as colored boxes forming a partition.
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    colors = plt.cm.Set2(np.linspace(0, 1, len(classes)))
    x_offset = 0

    for (rep, cls), col in zip(sorted(classes.items(), key=lambda x: str(x[0])), colors):
        members = sorted(cls, key=str)
        width = len(members) * 1.1 + 0.4
        rect = mpatches.FancyBboxPatch((x_offset, 0.2), width, 0.8,
                                        boxstyle='round,pad=0.08',
                                        facecolor=col, edgecolor='#2c3e50',
                                        linewidth=2, alpha=0.7)
        ax.add_patch(rect)
        ax.text(x_offset + width / 2, -0.15, f'[{rep}]',
                ha='center', va='top', fontsize=11, fontweight='bold')

        for i, m in enumerate(members):
            ax.text(x_offset + 0.2 + i * 1.1 + 0.45, 0.6, str(m),
                    ha='center', va='center', fontsize=13, fontweight='bold')

        x_offset += width + 0.3

    ax.set_xlim(-0.3, x_offset)
    ax.set_ylim(-0.5, 1.3)
    ax.axis('off')
    ax.set_title(title, fontsize=12, fontweight='bold')

    if created:
        return fig, ax


# ---------------------------------------------------------------------------
# Partially ordered sets (posets) and Hasse diagrams
# ---------------------------------------------------------------------------

def draw_hasse_diagram(elements: list, order_pairs: list[tuple],
                        ax=None, figsize=(7, 8), title='Hasse Diagram'):
    """
    Draw a Hasse diagram for a poset.

    The diagram removes reflexive pairs and transitive edges (cover relations only).

    Parameters
    ----------
    elements : list of elements
    order_pairs : list of (a, b) meaning a <= b (the full partial order relation)
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    pair_set = set(order_pairs)

    # Compute cover relations: (a, b) is a cover if a < b and no c with a < c < b
    def strictly_less(a, b):
        return (a, b) in pair_set and a != b

    covers = []
    for a, b in order_pairs:
        if a == b:
            continue
        is_cover = True
        for c in elements:
            if c != a and c != b and strictly_less(a, c) and strictly_less(c, b):
                is_cover = False
                break
        if is_cover:
            covers.append((a, b))

    # Assign levels by longest chain from minimal element
    level = {e: 0 for e in elements}
    changed = True
    while changed:
        changed = False
        for a, b in covers:
            if level[b] <= level[a]:
                level[b] = level[a] + 1
                changed = True

    # Assign x positions within each level
    levels_dict: dict[int, list] = {}
    for e in elements:
        lv = level[e]
        levels_dict.setdefault(lv, []).append(e)

    pos = {}
    for lv, elems in levels_dict.items():
        for i, e in enumerate(sorted(elems, key=str)):
            pos[e] = (i - (len(elems) - 1) / 2, lv)

    # Draw cover edges (upward)
    for a, b in covers:
        xa, ya = pos[a]
        xb, yb = pos[b]
        ax.plot([xa, xb], [ya, yb], 'k-', linewidth=1.8, zorder=1)

    # Draw nodes
    for e, (x, y) in pos.items():
        circle = plt.Circle((x, y), 0.22, color='#3498db', zorder=3)
        ax.add_patch(circle)
        ax.text(x, y, str(e), ha='center', va='center',
                fontsize=11, fontweight='bold', color='white', zorder=4)

    max_lv = max(level.values()) if level else 0
    ax.set_xlim(-max(2, len(elements)) / 2 - 0.5, max(2, len(elements)) / 2 + 0.5)
    ax.set_ylim(-0.5, max_lv + 0.5)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(title, fontsize=12, fontweight='bold')

    if created:
        return fig, ax


def poset_extrema(elements: list, order_pairs: list[tuple]) -> dict:
    """
    Find maximum, minimum, maximal, and minimal elements of a poset.

    Returns dict with keys: maximum, minimum, maximal (list), minimal (list).
    """
    pair_set = set(order_pairs)

    def leq(a, b):
        return (a, b) in pair_set

    maximal = [e for e in elements if not any(
        leq(e, b) and e != b for b in elements
    )]
    minimal = [e for e in elements if not any(
        leq(a, e) and a != e for a in elements
    )]
    maximum = next((e for e in elements if all(leq(a, e) for a in elements)), None)
    minimum = next((e for e in elements if all(leq(e, b) for b in elements)), None)

    return {
        'maximum': maximum,
        'minimum': minimum,
        'maximal': maximal,
        'minimal': minimal,
    }

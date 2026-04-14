"""
combinatorics.py -- Counting functions for MATH 223.

Covers: lists (multiplication principle), permutations, factorial, binomial
coefficients, multisets, inclusion-exclusion, pigeonhole.
"""

import math
import itertools
from typing import Sequence
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


# ---------------------------------------------------------------------------
# Lists and counting
# ---------------------------------------------------------------------------

def count_lists(sizes: Sequence[int], with_repetition: bool = True) -> int:
    """
    Count lists where position i is drawn from a set of size sizes[i].

    Parameters
    ----------
    sizes : sequence of int -- pool size at each position
    with_repetition : bool -- if True, repetition allowed (default)

    Returns
    -------
    int -- number of such lists
    """
    if with_repetition:
        result = 1
        for s in sizes:
            result *= s
        return result
    else:
        # Without repetition: positions must be distinct draws from the same pool
        # Assumes all positions draw from same pool of size sizes[0]
        n = sizes[0]
        k = len(sizes)
        return math.perm(n, k)


def draw_multiplication_table(set_sizes: Sequence[int], labels: Sequence[str] = None,
                               ax=None, figsize=(8, 6)):
    """
    Draw the multiplication principle as a grid for 2-element lists.

    Parameters
    ----------
    set_sizes : (n, m) for first and second set sizes
    labels : optional list of label sequences for each set
    """
    if len(set_sizes) != 2:
        raise ValueError("draw_multiplication_table requires exactly 2 sets")
    n, m = set_sizes
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    row_labels = labels[0] if labels else [str(i+1) for i in range(n)]
    col_labels = labels[1] if labels else [str(j+1) for j in range(m)]

    # Draw grid
    for i, r in enumerate(row_labels):
        for j, c in enumerate(col_labels):
            rect = mpatches.FancyBboxPatch((j, n - 1 - i), 1, 1,
                                            boxstyle="round,pad=0.05",
                                            facecolor='#d6eaf8', edgecolor='#2980b9',
                                            linewidth=1.5)
            ax.add_patch(rect)
            ax.text(j + 0.5, n - 0.5 - i, f'({r}, {c})',
                    ha='center', va='center', fontsize=11)

    # Axis labels
    for j, c in enumerate(col_labels):
        ax.text(j + 0.5, n + 0.3, c, ha='center', va='bottom', fontsize=12, fontweight='bold')
    for i, r in enumerate(row_labels):
        ax.text(-0.4, n - 0.5 - i, r, ha='right', va='center', fontsize=12, fontweight='bold')

    ax.set_xlim(-0.6, m + 0.1)
    ax.set_ylim(-0.3, n + 0.7)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(f'Lists of length 2: {n} x {m} = {n*m} lists\n'
                 f'(Multiplication Principle)',
                 fontsize=12, fontweight='bold')

    if created:
        return fig, ax


# ---------------------------------------------------------------------------
# Permutations and combinations
# ---------------------------------------------------------------------------

def P(n: int, k: int) -> int:
    """Number of k-permutations of n elements: n!/(n-k)!"""
    return math.perm(n, k)


def C(n: int, k: int) -> int:
    """Binomial coefficient: n choose k."""
    return math.comb(n, k)


def list_permutations(elements: list, k: int = None):
    """Return all k-permutations of elements."""
    if k is None:
        k = len(elements)
    return list(itertools.permutations(elements, k))


def list_combinations(elements: list, k: int):
    """Return all k-combinations of elements."""
    return list(itertools.combinations(elements, k))


def draw_binomial_triangle(n_rows: int = 8, ax=None, figsize=(10, 7)):
    """
    Draw Pascal's triangle up to n_rows rows with color gradient.
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    max_val = C(n_rows - 1, (n_rows - 1) // 2)
    for row in range(n_rows):
        for col in range(row + 1):
            val = C(row, col)
            x = col - row / 2
            y = -row
            intensity = val / max_val if max_val > 0 else 0
            color = plt.cm.Blues(0.2 + 0.7 * intensity)
            circle = plt.Circle((x, y), 0.35, color=color, zorder=2)
            ax.add_patch(circle)
            ax.text(x, y, str(val), ha='center', va='center',
                    fontsize=9 if n_rows <= 8 else 7, fontweight='bold', zorder=3)

    ax.set_xlim(-n_rows / 2 - 0.5, n_rows / 2 + 0.5)
    ax.set_ylim(-n_rows + 0.3, 1)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(f"Pascal's Triangle (first {n_rows} rows)\n"
                 r"$\binom{n}{k}$ = number of k-element subsets of an n-element set",
                 fontsize=12, fontweight='bold')

    if created:
        return fig, ax


def binomial_theorem_expansion(n: int, a_label: str = 'x', b_label: str = 'y') -> str:
    """
    Return the binomial theorem expansion of (a + b)^n as a string.
    """
    terms = []
    for k in range(n + 1):
        coeff = C(n, k)
        a_exp = n - k
        b_exp = k
        a_part = f'{a_label}^{a_exp}' if a_exp > 1 else (a_label if a_exp == 1 else '')
        b_part = f'{b_label}^{b_exp}' if b_exp > 1 else (b_label if b_exp == 1 else '')
        term = f'{coeff}{a_part}{b_part}' if coeff > 1 else f'{a_part}{b_part}'
        terms.append(term)
    return ' + '.join(terms)


# ---------------------------------------------------------------------------
# Multisets
# ---------------------------------------------------------------------------

def count_multisets(n: int, k: int) -> int:
    """
    Count multisets of size k from an n-element set.

    Formula: C(n + k - 1, k)
    """
    return C(n + k - 1, k)


def list_multisets(elements: list, k: int):
    """Return all multisets of size k from elements."""
    return list(itertools.combinations_with_replacement(elements, k))


# ---------------------------------------------------------------------------
# Inclusion-exclusion
# ---------------------------------------------------------------------------

def inclusion_exclusion(*set_sizes: int, intersections: dict = None) -> int:
    """
    Compute |A1 union A2 union ... An| using inclusion-exclusion.

    Parameters
    ----------
    set_sizes : individual |Ai| values
    intersections : dict mapping frozenset of indices to intersection size.
                    If None, assumes all intersections are 0.

    Returns
    -------
    int -- size of union
    """
    n = len(set_sizes)
    if intersections is None:
        intersections = {}

    total = 0
    for size in range(1, n + 1):
        sign = (-1) ** (size - 1)
        for combo in itertools.combinations(range(n), size):
            key = frozenset(combo)
            if size == 1:
                total += sign * set_sizes[combo[0]]
            else:
                total += sign * intersections.get(key, 0)
    return total


def draw_inclusion_exclusion_venn(sizes: Sequence[int],
                                   intersections: dict,
                                   labels: Sequence[str] = None,
                                   ax=None, figsize=(8, 7)):
    """
    Draw a 2 or 3-set Venn diagram for inclusion-exclusion visualization.

    Parameters
    ----------
    sizes : [|A|, |B|] or [|A|, |B|, |C|]
    intersections : dict with keys as frozensets of indices
    labels : set names
    """
    n_sets = len(sizes)
    if n_sets not in (2, 3):
        raise ValueError("Only 2 or 3 sets supported")

    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    if labels is None:
        labels = [chr(65 + i) for i in range(n_sets)]

    colors = ['#3498db', '#e74c3c', '#27ae60']
    alpha = 0.35

    if n_sets == 2:
        centers = [(-1.2, 0), (1.2, 0)]
    else:
        centers = [(-1.2, 0.7), (1.2, 0.7), (0, -0.9)]

    circles = []
    for i, (cx, cy) in enumerate(centers):
        circle = plt.Circle((cx, cy), 1.8, color=colors[i], alpha=alpha, linewidth=2,
                              edgecolor=colors[i])
        ax.add_patch(circle)
        circles.append(circle)
        ax.text(cx + (1.2 if i == 0 else -1.2 if i == 1 else 0) * 0.7,
                cy + (0 if i < 2 else -1.4),
                f'{labels[i]}\n|{labels[i]}| = {sizes[i]}',
                ha='center', fontsize=12, fontweight='bold', color=colors[i])

    # Annotate intersections
    if n_sets == 2:
        ab = intersections.get(frozenset({0, 1}), 0)
        ax.text(0, 0, f'|{labels[0]}∩{labels[1]}|\n= {ab}', ha='center', fontsize=11)
    else:
        ab = intersections.get(frozenset({0, 1}), 0)
        ac = intersections.get(frozenset({0, 2}), 0)
        bc = intersections.get(frozenset({1, 2}), 0)
        abc = intersections.get(frozenset({0, 1, 2}), 0)
        ax.text(0, 0.7, f'{ab}', ha='center', fontsize=10)
        ax.text(-0.75, -0.3, f'{ac}', ha='center', fontsize=10)
        ax.text(0.75, -0.3, f'{bc}', ha='center', fontsize=10)
        ax.text(0, 0.1, f'{abc}', ha='center', fontsize=10, fontweight='bold')

    union = inclusion_exclusion(*sizes, intersections=intersections)
    ax.set_xlim(-3.5, 3.5)
    ax.set_ylim(-3, 3)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(f'Inclusion-Exclusion: |Union| = {union}', fontsize=12, fontweight='bold')

    if created:
        return fig, ax


# ---------------------------------------------------------------------------
# Pigeonhole principle
# ---------------------------------------------------------------------------

def draw_pigeonhole(n_pigeons: int, n_holes: int, ax=None, figsize=(10, 5)):
    """
    Visualize the Pigeonhole Principle with a simple schematic.
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    import math as _math
    # Draw holes
    hole_colors = plt.cm.Set3(np.linspace(0, 1, n_holes))
    hole_xs = np.linspace(1, n_holes, n_holes)
    for i, (hx, hc) in enumerate(zip(hole_xs, hole_colors)):
        rect = mpatches.FancyBboxPatch((hx - 0.4, 0), 0.8, 1.5,
                                        boxstyle="round,pad=0.05",
                                        facecolor=hc, edgecolor='#7f8c8d', linewidth=1.5)
        ax.add_patch(rect)
        ax.text(hx, -0.2, f'Hole {i+1}', ha='center', fontsize=9)

    # Place pigeons using ceiling division
    pigeon_positions = []
    for p in range(n_pigeons):
        hole_idx = p % n_holes
        stack = p // n_holes
        hx = hole_xs[hole_idx]
        pigeon_positions.append((hx, 1.5 + 0.35 * stack))

    for px, py in pigeon_positions:
        ax.scatter(px, py, s=150, zorder=3, color='#e74c3c', edgecolors='#c0392b', linewidth=1.5)

    guaranteed = _math.ceil(n_pigeons / n_holes)
    ax.set_xlim(0, n_holes + 1)
    ax.set_ylim(-0.5, max(2.5, 1.5 + 0.35 * (n_pigeons // n_holes) + 0.5))
    ax.axis('off')
    ax.set_title(
        f'{n_pigeons} pigeons, {n_holes} holes -- '
        f'by PHP, at least one hole has >= {guaranteed} pigeon(s)',
        fontsize=11, fontweight='bold'
    )

    if created:
        return fig, ax

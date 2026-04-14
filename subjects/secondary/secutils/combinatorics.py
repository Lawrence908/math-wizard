"""Combinatorics helpers for secondary math: permutations, combinations, Pascal's triangle."""

import math
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

from mathcore.styles import KID_COLORS, KID_COLOR_CYCLE


def factorial(n):
    """Return n! as an integer. Raises ValueError if n < 0."""
    if n < 0:
        raise ValueError("factorial not defined for negative integers")
    return math.factorial(n)


def permutations(n, r):
    """
    Return nPr = n! / (n - r)!

    Raises ValueError if r > n or either is negative.
    """
    if n < 0 or r < 0:
        raise ValueError("n and r must be non-negative")
    if r > n:
        raise ValueError(f"r ({r}) cannot exceed n ({n})")
    return math.factorial(n) // math.factorial(n - r)


def combinations(n, r):
    """
    Return nCr = n! / (r! * (n - r)!)

    Raises ValueError if r > n or either is negative.
    """
    if n < 0 or r < 0:
        raise ValueError("n and r must be non-negative")
    if r > n:
        raise ValueError(f"r ({r}) cannot exceed n ({n})")
    return math.comb(n, r)


def pascal_triangle(n_rows):
    """
    Return the first n_rows rows of Pascal's triangle as a list of lists.

    Row 0 is [1], row 1 is [1, 1], etc.
    """
    rows = []
    for i in range(n_rows):
        row = [math.comb(i, k) for k in range(i + 1)]
        rows.append(row)
    return rows


def draw_pascal_triangle(n_rows=8, ax=None, figsize=(12, 7), highlight_row=None):
    """
    Draw Pascal's triangle as a visual with numbers in boxes.

    Parameters
    ----------
    n_rows : int
        Number of rows to display (0-indexed; row 0 = [1]).
    highlight_row : int, optional
        If given, highlight this row (0-indexed) in orange.

    Returns
    -------
    (fig, ax)
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    rows = pascal_triangle(n_rows)
    max_val = max(max(row) for row in rows)

    box_w = 1.0
    box_h = 0.7
    h_gap = 0.15
    v_gap = 0.1

    for row_i, row in enumerate(rows):
        n_elems = len(row)
        total_width = n_elems * box_w + (n_elems - 1) * h_gap
        x_start = -total_width / 2
        y = -(row_i * (box_h + v_gap))

        for col_i, val in enumerate(row):
            cx = x_start + col_i * (box_w + h_gap)

            if row_i == highlight_row:
                facecolor = "#ffd166"
                edgecolor = "#e07b00"
            else:
                intensity = val / max(max_val, 1)
                facecolor = (
                    1 - 0.6 * intensity,
                    1 - 0.4 * intensity,
                    1.0,
                )
                edgecolor = "#2c3e50"

            rect = mpatches.FancyBboxPatch(
                (cx, y), box_w, box_h,
                boxstyle="round,pad=0.05",
                facecolor=facecolor,
                edgecolor=edgecolor,
                linewidth=1.5,
            )
            ax.add_patch(rect)

            fontsize = max(6, 11 - n_rows // 2)
            ax.text(cx + box_w / 2, y + box_h / 2, str(val),
                    ha="center", va="center",
                    fontsize=fontsize, fontweight="bold", color="#2c3e50")

    total_height = n_rows * (box_h + v_gap)
    ax.set_xlim(-n_rows * (box_w + h_gap) / 2 - 0.5,
                 n_rows * (box_w + h_gap) / 2 + 0.5)
    ax.set_ylim(-total_height - 0.3, box_h + 0.3)
    ax.set_aspect("equal")
    ax.axis("off")

    title = f"Pascal's Triangle ({n_rows} rows)"
    if highlight_row is not None:
        title += f"  |  Row {highlight_row} highlighted"
    ax.set_title(title, fontsize=13, fontweight="bold", pad=10)
    fig.tight_layout()
    return fig, ax


def binomial_expansion(n, a_sym="x", b_sym="y"):
    """
    Compute the symbolic expansion of (x + y)^n using SymPy.

    Returns the expanded SymPy expression.
    """
    x = sp.Symbol(a_sym)
    y = sp.Symbol(b_sym)
    expr = sp.expand((x + y) ** n)
    return expr


def format_binomial_expansion(n, a_sym="x", b_sym="y"):
    """
    Return a formatted string for (x + y)^n using binomial coefficients.

    Example for n=3: C(3,0)x^3 + C(3,1)x^2 y + C(3,2)x y^2 + C(3,3)y^3
                  =  x^3 + 3x^2 y + 3x y^2 + y^3
    """
    terms = []
    for k in range(n + 1):
        c = math.comb(n, k)
        power_a = n - k
        power_b = k
        parts = []
        if c != 1 or (power_a == 0 and power_b == 0):
            parts.append(str(c))
        if power_a == 1:
            parts.append(a_sym)
        elif power_a > 1:
            parts.append(f"{a_sym}^{power_a}")
        if power_b == 1:
            parts.append(b_sym)
        elif power_b > 1:
            parts.append(f"{b_sym}^{power_b}")
        terms.append("".join(parts) if parts else "1")
    return " + ".join(terms)


def plot_combinations_bar(n, ax=None, figsize=(10, 5)):
    """
    Plot a bar chart of C(n, 0), C(n, 1), ..., C(n, n).

    Returns (fig, ax).
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    ks = list(range(n + 1))
    vals = [math.comb(n, k) for k in ks]
    colors = [KID_COLOR_CYCLE[i % len(KID_COLOR_CYCLE)] for i in ks]

    bars = ax.bar(ks, vals, color=colors, edgecolor="#2c3e50", linewidth=1.2)

    for bar, v in zip(bars, vals):
        ax.text(bar.get_x() + bar.get_width() / 2,
                bar.get_height() + max(vals) * 0.01,
                str(v), ha="center", va="bottom",
                fontsize=max(7, 11 - n // 3), fontweight="bold")

    ax.set_xlabel("k", fontsize=12)
    ax.set_ylabel("C(n, k)", fontsize=12)
    ax.set_xticks(ks)
    ax.set_title(f"Binomial Coefficients for n = {n}  (row {n} of Pascal's triangle)",
                 fontsize=12, fontweight="bold")
    ax.grid(True, axis="y", alpha=0.3)
    fig.tight_layout()
    return fig, ax


def count_arrangements(items_list):
    """
    Count distinct arrangements of a list that may have repeated elements.

    Uses the multinomial formula: n! / (k1! * k2! * ...)

    Parameters
    ----------
    items_list : list
        E.g. ['A', 'A', 'B', 'C'] -> 4! / (2! * 1! * 1!) = 12

    Returns
    -------
    int
    """
    from collections import Counter
    n = len(items_list)
    counts = Counter(items_list)
    denom = 1
    for cnt in counts.values():
        denom *= math.factorial(cnt)
    return math.factorial(n) // denom

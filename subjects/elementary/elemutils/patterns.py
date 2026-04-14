"""Multiplication tables, skip counting, factors."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from mathcore.styles import KID_COLORS


def multiplication_table(size=10, highlight_row=None, highlight_col=None,
                          figsize=(8, 8), title=""):
    """
    Draw a colorful multiplication table.

    Parameters
    ----------
    size : int
        Table goes from 1 to size.
    highlight_row, highlight_col : int, optional
        Highlight a specific row/column.
    """
    fig, ax = plt.subplots(figsize=figsize)

    # Background colors based on product magnitude
    max_val = size * size
    for i in range(1, size + 1):
        for j in range(1, size + 1):
            product = i * j
            # Color intensity by magnitude
            intensity = product / max_val
            if highlight_row == i or highlight_col == j:
                color = KID_COLORS["yellow"]
                alpha = 0.6
            else:
                color = KID_COLORS["blue"]
                alpha = intensity * 0.5

            rect = Rectangle((j - 0.5, size - i + 0.5), 1, 1,
                             facecolor=color, alpha=alpha,
                             edgecolor="#999", linewidth=0.5)
            ax.add_patch(rect)
            ax.text(j, size - i + 1, str(product),
                    ha="center", va="center", fontsize=10, fontweight="bold",
                    color="#333")

    # Row/column headers
    for i in range(1, size + 1):
        ax.text(i, size + 1.3, str(i), ha="center", va="center",
                fontsize=13, fontweight="bold", color=KID_COLORS["red"])
        ax.text(-0.3, size - i + 1, str(i), ha="center", va="center",
                fontsize=13, fontweight="bold", color=KID_COLORS["red"])

    ax.text(-0.3, size + 1.3, "×", ha="center", va="center",
            fontsize=16, fontweight="bold", color="#333")

    ax.set_xlim(-0.8, size + 0.8)
    ax.set_ylim(0.2, size + 1.8)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=15, fontweight="bold", pad=10)
    else:
        ax.set_title("Multiplication Table", fontsize=15, fontweight="bold", pad=10)

    return fig, ax


def skip_count(start, step, length):
    """Return a list of numbers in a skip-counting sequence."""
    return [start + i * step for i in range(length)]


def factor_pairs(n):
    """Return all factor pairs (a, b) where a * b = n and a <= b."""
    pairs = []
    for a in range(1, int(n ** 0.5) + 1):
        if n % a == 0:
            pairs.append((a, n // a))
    return pairs


def draw_factor_pairs(n, figsize=(10, 4), title=""):
    """Visualize all factor pairs of n as rectangles."""
    pairs = factor_pairs(n)
    fig, axes = plt.subplots(1, len(pairs), figsize=figsize)
    if len(pairs) == 1:
        axes = [axes]

    from .arithmetic import draw_array
    for ax, (a, b) in zip(axes, pairs):
        draw_array(a, b, ax=ax)
        ax.set_title(f"{a} × {b}", fontsize=12, fontweight="bold")

    fig.suptitle(f"Factor pairs of {n}" if not title else title,
                 fontsize=15, fontweight="bold")
    fig.tight_layout()
    return fig, axes

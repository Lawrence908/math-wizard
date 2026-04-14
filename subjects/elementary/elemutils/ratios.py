"""Ratio and rate visualization helpers for grade 6."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
from math import gcd

from mathcore.styles import KID_COLORS, KID_COLOR_CYCLE


def simplify_ratio(a, b):
    """Return simplest form of a ratio (a:b)."""
    if a == 0 and b == 0:
        return 0, 0
    g = gcd(int(a), int(b))
    return a // g, b // g


def ratio_table(a, b, n_rows=5):
    """
    Generate a table of equivalent ratios.

    Returns a list of (first, second) tuples representing k*a : k*b
    for k in 1..n_rows.
    """
    return [(a * k, b * k) for k in range(1, n_rows + 1)]


def unit_rate(a, b):
    """Return a per b as a float (e.g., 12 cookies for 3 people → 4 per person)."""
    return a / b


def are_equivalent_ratios(ratio1, ratio2):
    """Check if two ratios are equivalent (cross-multiply test)."""
    return ratio1[0] * ratio2[1] == ratio2[0] * ratio1[1]


def draw_ratio(a, b, label_a="", label_b="", color_a=None, color_b=None,
                ax=None, figsize=(10, 4), title=""):
    """
    Visualize a ratio a:b as two groups of colored circles.

    e.g., draw_ratio(3, 2, label_a='apples', label_b='oranges')
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if color_a is None:
        color_a = KID_COLORS["red"]
    if color_b is None:
        color_b = KID_COLORS["blue"]

    # Draw a group
    for i in range(a):
        circ = Circle((i, 1), 0.38,
                      facecolor=color_a, edgecolor="#333", linewidth=1.5)
        ax.add_patch(circ)

    # Separator
    sep_x = max(a, 1) + 0.5
    ax.text(sep_x, 1, ":", fontsize=32, ha="center", va="center",
            fontweight="bold", color="#333")

    # Draw b group
    start_b = sep_x + 0.8
    for i in range(b):
        circ = Circle((start_b + i, 1), 0.38,
                      facecolor=color_b, edgecolor="#333", linewidth=1.5)
        ax.add_patch(circ)

    # Labels
    if label_a:
        ax.text((a - 1) / 2 if a > 0 else 0, 0.2, label_a,
                ha="center", fontsize=11, color=color_a, fontweight="bold")
    if label_b:
        ax.text(start_b + (b - 1) / 2 if b > 0 else start_b, 0.2, label_b,
                ha="center", fontsize=11, color=color_b, fontweight="bold")

    # Ratio label
    ax.text((sep_x + start_b + b) / 2 - 0.5, 2.2, f"{a} : {b}",
            ha="center", fontsize=18, fontweight="bold", color="#333")

    total_w = start_b + max(b, 1) + 1
    ax.set_xlim(-1, total_w)
    ax.set_ylim(-0.3, 2.8)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)

    return fig, ax


def draw_ratio_table(a, b, n_rows=5, ax=None, figsize=(6, 6),
                      label_a="A", label_b="B", title=""):
    """
    Visualize equivalent ratios as a 2-column table.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    ratios = ratio_table(a, b, n_rows)

    # Header row
    ax.text(0.5, n_rows + 0.5, label_a, ha="center", va="center",
            fontsize=14, fontweight="bold", color=KID_COLORS["red"])
    ax.text(2.5, n_rows + 0.5, label_b, ha="center", va="center",
            fontsize=14, fontweight="bold", color=KID_COLORS["blue"])

    # Rows
    for i, (ra, rb) in enumerate(ratios):
        row_y = n_rows - 1 - i + 0.5
        color = KID_COLOR_CYCLE[i % len(KID_COLOR_CYCLE)]

        # Background band
        rect = Rectangle((-0.3, row_y - 0.4), 3.6, 0.8,
                         facecolor=color, alpha=0.15,
                         edgecolor=color, linewidth=1.5)
        ax.add_patch(rect)

        ax.text(0.5, row_y, str(ra), ha="center", va="center",
                fontsize=16, fontweight="bold", color="#333")
        ax.text(1.5, row_y, ":", ha="center", va="center",
                fontsize=18, fontweight="bold", color="#666")
        ax.text(2.5, row_y, str(rb), ha="center", va="center",
                fontsize=16, fontweight="bold", color="#333")

    # Horizontal line under header
    ax.plot([-0.3, 3.3], [n_rows, n_rows], color="#333", linewidth=2)

    ax.set_xlim(-0.8, 3.8)
    ax.set_ylim(-0.5, n_rows + 1.3)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)

    return fig, ax

"""Integer (positive and negative number) visualization helpers."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

from mathcore.styles import KID_COLORS, KID_COLOR_CYCLE


def draw_integer_number_line(start=-10, end=10, highlight=None, ax=None,
                             figsize=(12, 3), title=""):
    """
    Draw a number line showing both negative and positive integers.

    Parameters
    ----------
    highlight : int or list of int, optional
        Integer(s) to highlight with a colored dot.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    # Main line
    padding = (end - start) * 0.05
    ax.set_xlim(start - padding, end + padding)
    ax.set_ylim(-1, 1.2)
    ax.axhline(y=0, color="#333", linewidth=2, zorder=1)

    # Arrow at each end
    ax.annotate("", xy=(end + padding * 0.8, 0), xytext=(end, 0),
                arrowprops=dict(arrowstyle="->", color="#333", lw=2))
    ax.annotate("", xy=(start - padding * 0.8, 0), xytext=(start, 0),
                arrowprops=dict(arrowstyle="->", color="#333", lw=2))

    # Zero marker (bigger)
    ax.plot([0, 0], [-0.25, 0.25], color=KID_COLORS["purple"], linewidth=3)

    # Ticks and labels
    for val in range(start, end + 1):
        if val == 0:
            continue
        ax.plot([val, val], [-0.15, 0.15], color="#333", linewidth=1.5)
        color = KID_COLORS["red"] if val < 0 else KID_COLORS["blue"]
        ax.text(val, -0.45, str(val), ha="center", va="top", fontsize=11,
                color=color, fontweight="bold")
    # Zero label
    ax.text(0, -0.45, "0", ha="center", va="top", fontsize=13,
            color=KID_COLORS["purple"], fontweight="bold")

    # Negative and positive labels
    ax.text((start + 0) / 2, 0.8, "Negative numbers", ha="center",
            color=KID_COLORS["red"], fontweight="bold", fontsize=11)
    ax.text((end + 0) / 2, 0.8, "Positive numbers", ha="center",
            color=KID_COLORS["blue"], fontweight="bold", fontsize=11)

    # Highlights
    if highlight is not None:
        if isinstance(highlight, (int, float)):
            highlight = [highlight]
        for i, val in enumerate(highlight):
            color = KID_COLOR_CYCLE[i % len(KID_COLOR_CYCLE)]
            ax.plot(val, 0, "o", color=color, markersize=14,
                    markeredgecolor="#333", markeredgewidth=2, zorder=5)

    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)

    return fig, ax


def draw_integer_hop(start, operation, value, ax=None, figsize=(12, 3),
                      title=""):
    """
    Visualize integer addition or subtraction as a hop on the number line.

    Parameters
    ----------
    start : int
        Starting position.
    operation : str
        '+' or '-'.
    value : int
        The number being added or subtracted.
    """
    if operation == "+":
        end_val = start + value
    else:
        end_val = start - value

    # Compute line range that includes both start and end
    line_start = min(start, end_val) - 3
    line_end = max(start, end_val) + 3

    fig, ax = draw_integer_number_line(line_start, line_end, ax=ax,
                                        figsize=figsize)

    # Highlight start (blue) and end (green)
    ax.plot(start, 0, "o", color=KID_COLORS["blue"], markersize=14,
            markeredgecolor="#333", markeredgewidth=2, zorder=5)
    ax.text(start, -0.85, f"start: {start}", ha="center", fontsize=10,
            color=KID_COLORS["blue"], fontweight="bold")

    ax.plot(end_val, 0, "o", color=KID_COLORS["green"], markersize=14,
            markeredgecolor="#333", markeredgewidth=2, zorder=5)
    ax.text(end_val, -0.85, f"end: {end_val}", ha="center", fontsize=10,
            color=KID_COLORS["green"], fontweight="bold")

    # Arc from start to end
    theta = np.linspace(0, np.pi, 60)
    cx = (start + end_val) / 2
    r = abs(end_val - start) / 2
    arc_x = cx + r * np.cos(theta)
    arc_y = 0.2 + r * np.sin(theta) * 0.4
    color = KID_COLORS["green"] if value >= 0 and operation == "+" else KID_COLORS["red"]
    ax.plot(arc_x, arc_y, color=color, linewidth=3)

    # Arrowhead pointing to end
    if end_val != start:
        direction = 1 if end_val > start else -1
        ax.annotate("", xy=(end_val, 0.15),
                    xytext=(end_val - 0.3 * direction, 0.4),
                    arrowprops=dict(arrowstyle="->", color=color, lw=2))

    # Label the hop
    dir_word = "right" if end_val > start else ("left" if end_val < start else "stay")
    ax.text(cx, r * 0.45 + 0.5, f"{operation} {value} ({dir_word})",
            ha="center", fontsize=12, color=color, fontweight="bold")

    # Main equation at top
    ax.text(cx, 1.05, f"{start} {operation} {value} = {end_val}",
            ha="center", fontsize=14, fontweight="bold", color="#333")

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)

    return fig, ax


def add_integers(a, b):
    """Add two integers (just returns a + b, but named for pedagogy)."""
    return a + b


def subtract_integers(a, b):
    """Subtract: a - b."""
    return a - b


def compare_integers(a, b):
    """Compare two integers. Returns '<', '>', or '='."""
    if a < b:
        return "<"
    if a > b:
        return ">"
    return "="


def order_integers(integers, ascending=True):
    """Sort a list of integers."""
    return sorted(integers, reverse=not ascending)


def multiply_integers(a, b):
    """Multiply two integers. Returns the product."""
    return a * b


def divide_integers(a, b):
    """Divide two integers. Returns a/b (may be float)."""
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def sign_rules_table():
    """
    Return the integer sign rules as a table for display.

    Returns a list of (op, description, example) tuples.
    """
    return [
        ("(+) × (+) = +", "Positive × Positive = Positive", "3 × 4 = 12"),
        ("(-) × (-) = +", "Negative × Negative = Positive", "(-3) × (-4) = 12"),
        ("(+) × (-) = -", "Positive × Negative = Negative", "3 × (-4) = -12"),
        ("(-) × (+) = -", "Negative × Positive = Negative", "(-3) × 4 = -12"),
    ]


def draw_integer_multiplication(a, b, ax=None, figsize=(11, 3), title=""):
    """
    Visualize integer multiplication as repeated hops on a number line.

    Shows a × b by making b hops of size a (or vice versa).
    """
    result = a * b
    # Determine hop size and number
    if abs(b) <= 6:
        hop_size = a
        n_hops = abs(b)
        direction = 1 if b > 0 else -1
    else:
        hop_size = b
        n_hops = abs(a)
        direction = 1 if a > 0 else -1

    line_start = min(0, result) - 3
    line_end = max(0, result) + 3
    fig, ax = draw_integer_number_line(line_start, line_end, ax=ax,
                                        figsize=figsize)

    # Highlight 0 and result
    ax.plot(0, 0, "o", color=KID_COLORS["blue"], markersize=12,
            markeredgecolor="#333", markeredgewidth=2, zorder=5)
    ax.plot(result, 0, "o", color=KID_COLORS["green"], markersize=14,
            markeredgecolor="#333", markeredgewidth=2, zorder=5)
    ax.text(result, -0.85, f"result: {result}", ha="center", fontsize=10,
            color=KID_COLORS["green"], fontweight="bold")

    ax.text((0 + result) / 2, 1.1, f"{a} × {b} = {result}",
            ha="center", fontsize=14, fontweight="bold", color="#333")

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)

    return fig, ax

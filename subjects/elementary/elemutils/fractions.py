"""Fraction visualization helpers for elementary math."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Wedge, Circle
from math import gcd

from mathcore.styles import KID_COLORS, KID_COLOR_CYCLE


def draw_fraction_bar(numerator, denominator, ax=None, figsize=(10, 2),
                      color=None, title="", show_label=True):
    """
    Draw a horizontal fraction bar showing numerator/denominator.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if color is None:
        color = KID_COLORS["blue"]

    bar_width = 8
    bar_height = 1
    segment_width = bar_width / denominator

    for i in range(denominator):
        x = i * segment_width
        if i < numerator:
            rect = Rectangle((x, 0), segment_width, bar_height,
                             facecolor=color, edgecolor="#333", linewidth=2)
        else:
            rect = Rectangle((x, 0), segment_width, bar_height,
                             facecolor="white", edgecolor="#333", linewidth=2)
        ax.add_patch(rect)

    if show_label:
        ax.text(bar_width + 0.5, bar_height / 2,
                f"{numerator}/{denominator}",
                fontsize=24, fontweight="bold", va="center", color=color)

    ax.set_xlim(-0.5, bar_width + 3)
    ax.set_ylim(-0.5, bar_height + 0.5)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)

    return fig, ax


def draw_fraction_pie(numerator, denominator, ax=None, figsize=(5, 5),
                     color=None, title="", show_label=True):
    """
    Draw a pie/pizza chart showing numerator/denominator.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if color is None:
        color = KID_COLORS["red"]

    angle_per_slice = 360 / denominator

    for i in range(denominator):
        start_angle = 90 - (i + 1) * angle_per_slice
        end_angle = 90 - i * angle_per_slice
        if i < numerator:
            wedge = Wedge((0, 0), 1, start_angle, end_angle,
                          facecolor=color, edgecolor="#333", linewidth=2)
        else:
            wedge = Wedge((0, 0), 1, start_angle, end_angle,
                          facecolor="white", edgecolor="#333", linewidth=2)
        ax.add_patch(wedge)

    ax.set_xlim(-1.3, 1.3)
    ax.set_ylim(-1.3, 1.3)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if show_label:
        label = title if title else f"{numerator}/{denominator}"
        ax.set_title(label, fontsize=18, fontweight="bold", pad=10, color=color)

    return fig, ax


def compare_fractions(frac1, frac2, figsize=(12, 3)):
    """
    Side-by-side fraction bar comparison.

    Parameters
    ----------
    frac1, frac2 : tuple of (numerator, denominator)
    """
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=figsize)

    draw_fraction_bar(frac1[0], frac1[1], ax=ax1, color=KID_COLORS["blue"])
    draw_fraction_bar(frac2[0], frac2[1], ax=ax2, color=KID_COLORS["red"])

    val1 = frac1[0] / frac1[1]
    val2 = frac2[0] / frac2[1]

    if abs(val1 - val2) < 1e-9:
        verdict = f"{frac1[0]}/{frac1[1]} = {frac2[0]}/{frac2[1]} (equivalent!)"
        color = KID_COLORS["green"]
    elif val1 > val2:
        verdict = f"{frac1[0]}/{frac1[1]} > {frac2[0]}/{frac2[1]}"
        color = KID_COLORS["orange"]
    else:
        verdict = f"{frac1[0]}/{frac1[1]} < {frac2[0]}/{frac2[1]}"
        color = KID_COLORS["orange"]

    fig.suptitle(verdict, fontsize=16, fontweight="bold", color=color)
    fig.tight_layout()
    return fig, (ax1, ax2)


def draw_fraction_number_line(fractions_list, ax=None, figsize=(12, 3),
                               max_val=1, title=""):
    """
    Draw a number line with fractions marked on it.

    Parameters
    ----------
    fractions_list : list of tuple (numerator, denominator)
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    ax.axhline(y=0, color="#333", linewidth=2)

    # 0 and max_val markers
    for val in [0, max_val]:
        ax.plot([val, val], [-0.15, 0.15], color="#333", linewidth=2)
        ax.text(val, -0.35, str(val), ha="center", fontsize=13, fontweight="bold")

    # Fraction markers
    for i, (n, d) in enumerate(fractions_list):
        value = n / d
        color = KID_COLOR_CYCLE[i % len(KID_COLOR_CYCLE)]
        ax.plot([value, value], [-0.1, 0.1], color=color, linewidth=3)
        ax.text(value, 0.25, f"{n}/{d}", ha="center", fontsize=12,
                color=color, fontweight="bold")

    padding = max_val * 0.05
    ax.set_xlim(-padding, max_val + padding)
    ax.set_ylim(-0.6, 0.6)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)

    return fig, ax


def simplify_fraction(numerator, denominator):
    """Return the simplest form (numerator, denominator)."""
    g = gcd(numerator, denominator)
    return numerator // g, denominator // g


def are_equivalent(frac1, frac2):
    """Check if two fractions are equivalent."""
    return frac1[0] * frac2[1] == frac2[0] * frac1[1]


def equivalent_fractions(numerator, denominator, n_examples=5):
    """Generate a list of n equivalent fractions starting from (n/d)."""
    n, d = simplify_fraction(numerator, denominator)
    return [(n * k, d * k) for k in range(1, n_examples + 1)]


def draw_equivalent_split(numerator, denominator, split_factor, figsize=(12, 4)):
    """
    Show how splitting each piece of a fraction creates an equivalent fraction.

    e.g., 1/2 with split_factor=2 shows 1/2 on the left, 2/4 on the right.
    """
    new_num = numerator * split_factor
    new_den = denominator * split_factor

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize)
    draw_fraction_bar(numerator, denominator, ax=ax1, color=KID_COLORS["blue"])
    ax1.set_title(f"Before: {numerator}/{denominator}", fontsize=13, fontweight="bold")
    draw_fraction_bar(new_num, new_den, ax=ax2, color=KID_COLORS["green"])
    ax2.set_title(f"After splitting: {new_num}/{new_den}",
                  fontsize=13, fontweight="bold")

    fig.suptitle(
        f"Same amount! {numerator}/{denominator} = {new_num}/{new_den}",
        fontsize=15, fontweight="bold", color=KID_COLORS["purple"],
    )
    fig.tight_layout()
    return fig, (ax1, ax2)


def lcm(a, b):
    """Least common multiple of two integers."""
    from math import gcd as _gcd
    return a * b // _gcd(a, b)


def common_denominator(frac1, frac2):
    """
    Convert two fractions to have a common denominator (the LCM).

    Returns ((new_num1, new_den), (new_num2, new_den)).
    """
    d = lcm(frac1[1], frac2[1])
    return (frac1[0] * (d // frac1[1]), d), (frac2[0] * (d // frac2[1]), d)


def add_fractions(frac1, frac2):
    """Add two fractions and return the simplified result."""
    a, d = common_denominator(frac1, frac2)
    result_num = a[0] + d[0]
    return simplify_fraction(result_num, a[1])


def subtract_fractions(frac1, frac2):
    """Subtract frac2 from frac1 and return the simplified result."""
    a, d = common_denominator(frac1, frac2)
    result_num = a[0] - d[0]
    return simplify_fraction(result_num, a[1])


def multiply_fractions(frac1, frac2):
    """Multiply two fractions and return the simplified result."""
    return simplify_fraction(frac1[0] * frac2[0], frac1[1] * frac2[1])


def draw_fraction_addition(frac1, frac2, figsize=(12, 5)):
    """
    Visualize adding two fractions with fraction bars.

    Shows: frac1 bar, frac2 bar, and the sum bar.
    """
    fig, axes = plt.subplots(3, 1, figsize=figsize)

    # Bar 1
    draw_fraction_bar(frac1[0], frac1[1], ax=axes[0], color=KID_COLORS["blue"])
    axes[0].set_title(f"{frac1[0]}/{frac1[1]}", fontsize=14, fontweight="bold",
                       color=KID_COLORS["blue"], loc="left")

    # Bar 2
    draw_fraction_bar(frac2[0], frac2[1], ax=axes[1], color=KID_COLORS["red"])
    axes[1].set_title(f"+ {frac2[0]}/{frac2[1]}", fontsize=14, fontweight="bold",
                       color=KID_COLORS["red"], loc="left")

    # Result
    result = add_fractions(frac1, frac2)
    # Use LCD to draw the result bar correctly
    cd = common_denominator(frac1, frac2)
    result_den_unsimplified = cd[0][1]
    result_num_unsimplified = cd[0][0] + cd[1][0]
    draw_fraction_bar(result_num_unsimplified, result_den_unsimplified,
                      ax=axes[2], color=KID_COLORS["green"])
    axes[2].set_title(
        f"= {result_num_unsimplified}/{result_den_unsimplified} = {result[0]}/{result[1]}",
        fontsize=14, fontweight="bold", color=KID_COLORS["green"], loc="left",
    )

    fig.suptitle(
        f"{frac1[0]}/{frac1[1]} + {frac2[0]}/{frac2[1]} = {result[0]}/{result[1]}",
        fontsize=16, fontweight="bold",
    )
    fig.tight_layout()
    return fig, axes


def draw_mixed_number(whole, numerator, denominator, figsize=(10, 3), title=""):
    """
    Visualize a mixed number (e.g., 2 1/3) as whole pies + a fractional pie.
    """
    n_pies = whole + (1 if numerator > 0 else 0)
    fig, axes = plt.subplots(1, max(n_pies, 1), figsize=figsize)
    if n_pies == 1:
        axes = [axes]

    for i in range(whole):
        draw_fraction_pie(denominator, denominator, ax=axes[i],
                          color=KID_COLORS["red"], show_label=False)

    if numerator > 0:
        draw_fraction_pie(numerator, denominator, ax=axes[whole],
                          color=KID_COLORS["red"], show_label=False)

    # Title with the mixed number
    if numerator > 0:
        mixed_str = f"{whole} {numerator}/{denominator}"
        improper_num = whole * denominator + numerator
        improper_str = f"{improper_num}/{denominator}"
        full_title = title if title else f"{mixed_str}  =  {improper_str}"
    else:
        full_title = title if title else f"{whole}"

    fig.suptitle(full_title, fontsize=18, fontweight="bold",
                 color=KID_COLORS["blue"])
    fig.tight_layout()
    return fig, axes


def mixed_to_improper(whole, numerator, denominator):
    """Convert a mixed number to an improper fraction."""
    return (whole * denominator + numerator, denominator)


def improper_to_mixed(numerator, denominator):
    """Convert an improper fraction to (whole, num, den). For proper fractions
    returns (0, num, den)."""
    whole = numerator // denominator
    num = numerator % denominator
    return (whole, num, denominator)


def draw_fraction_multiplication(frac1, frac2, figsize=(10, 5), title=""):
    """
    Visualize multiplying two fractions with an area model.

    Shows a rectangle divided into a grid. The shaded overlap is the answer.
    Example: 1/2 × 1/3 = 1/6 -- a 2x3 grid with 1 cell shaded.
    """
    n1, d1 = frac1
    n2, d2 = frac2

    fig, ax = plt.subplots(figsize=figsize)

    # Grid: d2 columns × d1 rows
    cell_w = 1
    cell_h = 1

    for row in range(d1):
        for col in range(d2):
            # Shaded if row < n1 AND col < n2
            shaded = (row < n1) and (col < n2)
            color = KID_COLORS["purple"] if shaded else "white"
            alpha = 0.6 if shaded else 1.0
            rect = Rectangle((col * cell_w, (d1 - 1 - row) * cell_h),
                             cell_w, cell_h,
                             facecolor=color, alpha=alpha,
                             edgecolor="#333", linewidth=2)
            ax.add_patch(rect)

    # Highlight the vertical strip for frac1 (light blue) outside the grid
    ax.add_patch(Rectangle((-0.6, (d1 - n1) * cell_h),
                           0.3, n1 * cell_h,
                           facecolor=KID_COLORS["blue"], alpha=0.5,
                           edgecolor=KID_COLORS["blue"], linewidth=2))
    ax.text(-0.8, d1 * cell_h / 2, f"{n1}/{d1}",
            ha="right", va="center", fontsize=16, fontweight="bold",
            color=KID_COLORS["blue"])

    # Highlight horizontal strip for frac2 (light red) on top
    ax.add_patch(Rectangle((0, d1 * cell_h + 0.1),
                           n2 * cell_w, 0.3,
                           facecolor=KID_COLORS["red"], alpha=0.5,
                           edgecolor=KID_COLORS["red"], linewidth=2))
    ax.text(d2 * cell_w / 2, d1 * cell_h + 0.55, f"{n2}/{d2}",
            ha="center", fontsize=16, fontweight="bold",
            color=KID_COLORS["red"])

    result = multiply_fractions(frac1, frac2)
    total_shaded = n1 * n2
    total_cells = d1 * d2
    eq_str = f"{n1}/{d1} × {n2}/{d2} = {total_shaded}/{total_cells} = {result[0]}/{result[1]}"
    ax.text(d2 * cell_w / 2, -0.8, eq_str,
            ha="center", fontsize=14, fontweight="bold", color="#333")

    ax.set_xlim(-1.5, d2 * cell_w + 0.5)
    ax.set_ylim(-1.2, d1 * cell_h + 1.2)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=15, fontweight="bold", pad=15)

    return fig, ax


def reciprocal(frac):
    """Return the reciprocal (flipped) fraction."""
    return frac[1], frac[0]


def divide_fractions(frac1, frac2):
    """Divide frac1 by frac2 using the reciprocal method. Returns simplified tuple."""
    recip = reciprocal(frac2)
    return multiply_fractions(frac1, recip)


def draw_fraction_division(frac1, frac2, figsize=(12, 4), title=""):
    """
    Visualize division of frac1 by frac2 with two fraction bars and the result.

    Shows 'How many frac2s fit into frac1?'
    """
    fig, axes = plt.subplots(3, 1, figsize=figsize)

    draw_fraction_bar(frac1[0], frac1[1], ax=axes[0], color=KID_COLORS["blue"])
    axes[0].set_title(f"{frac1[0]}/{frac1[1]}", fontsize=14, fontweight="bold",
                       color=KID_COLORS["blue"], loc="left")

    draw_fraction_bar(frac2[0], frac2[1], ax=axes[1], color=KID_COLORS["red"])
    axes[1].set_title(f"÷ {frac2[0]}/{frac2[1]}", fontsize=14, fontweight="bold",
                       color=KID_COLORS["red"], loc="left")

    result = divide_fractions(frac1, frac2)
    # Show reciprocal step visually: result = frac1 × (1/frac2)
    draw_fraction_bar(result[0], result[1], ax=axes[2],
                      color=KID_COLORS["green"])
    axes[2].set_title(f"= {frac1[0]}/{frac1[1]} × {frac2[1]}/{frac2[0]} = {result[0]}/{result[1]}",
                       fontsize=14, fontweight="bold",
                       color=KID_COLORS["green"], loc="left")

    fig.suptitle(
        f"{frac1[0]}/{frac1[1]} ÷ {frac2[0]}/{frac2[1]} = {result[0]}/{result[1]}",
        fontsize=16, fontweight="bold",
    )
    fig.tight_layout()
    return fig, axes

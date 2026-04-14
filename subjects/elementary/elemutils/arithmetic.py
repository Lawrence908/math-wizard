"""Arithmetic visualization helpers for elementary math."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyBboxPatch

from mathcore.styles import KID_COLORS, KID_COLOR_CYCLE
from mathcore.plotting import setup_grid_paper


def draw_groups(n_groups, n_per_group, ax=None, figsize=(10, 4),
                shape="circle", colors=None, title=""):
    """
    Draw n_groups of n_per_group objects as equal groups.

    Visualizes multiplication: n_groups * n_per_group = total.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if colors is None:
        colors = KID_COLOR_CYCLE

    group_width = n_per_group + 0.8
    total_width = n_groups * group_width

    for g in range(n_groups):
        color = colors[g % len(colors)]
        group_x = g * group_width

        # Group background (rounded rectangle)
        box = FancyBboxPatch(
            (group_x - 0.3, -0.5),
            n_per_group - 0.2, 1.4,
            boxstyle="round,pad=0.1,rounding_size=0.2",
            facecolor=color, alpha=0.15, edgecolor=color, linewidth=2,
        )
        ax.add_patch(box)

        for i in range(n_per_group):
            if shape == "circle":
                circ = Circle((group_x + i, 0.2), 0.35,
                              facecolor=color, edgecolor="#333", linewidth=1.5)
                ax.add_patch(circ)
            elif shape == "square":
                sq = Rectangle((group_x + i - 0.3, -0.1), 0.6, 0.6,
                               facecolor=color, edgecolor="#333", linewidth=1.5)
                ax.add_patch(sq)

    ax.set_xlim(-1, total_width)
    ax.set_ylim(-1.5, 1.8)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    total = n_groups * n_per_group
    ax.text(total_width / 2 - 0.5, -1.2,
            f"{n_groups} groups × {n_per_group} = {total}",
            ha="center", fontsize=16, fontweight="bold", color="#333")

    if title:
        ax.set_title(title, fontsize=15, fontweight="bold", pad=15)

    return fig, ax


def draw_array(rows, cols, ax=None, figsize=(7, 6), color=None, title=""):
    """
    Draw a rectangular array of dots -- the "area model" of multiplication.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if color is None:
        color = KID_COLORS["blue"]

    for r in range(rows):
        for c in range(cols):
            circ = Circle((c, rows - 1 - r), 0.38,
                          facecolor=color, edgecolor="#333", linewidth=1.5)
            ax.add_patch(circ)

    ax.set_xlim(-0.8, cols - 0.2)
    ax.set_ylim(-1.2, rows - 0.2)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    total = rows * cols
    # Dimension labels
    ax.text(-0.6, rows / 2 - 0.5, f"{rows}", fontsize=18, fontweight="bold",
            ha="right", va="center", color="#666")
    ax.text(cols / 2 - 0.5, -0.8, f"{cols}", fontsize=18, fontweight="bold",
            ha="center", va="top", color="#666")
    ax.text(cols / 2 - 0.5, -1.1, f"{rows} × {cols} = {total}",
            ha="center", fontsize=14, fontweight="bold", color="#333")

    if title:
        ax.set_title(title, fontsize=15, fontweight="bold", pad=15)

    return fig, ax


def draw_number_line_hop(start, hop_size, n_hops, ax=None, figsize=(12, 3),
                          max_val=None, title=""):
    """
    Draw a number line with labeled hops -- visualizes multiplication as
    repeated addition / skip counting.
    """
    end_val = start + hop_size * n_hops
    if max_val is None:
        max_val = max(end_val + 1, 10)

    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    ax.set_xlim(-0.5, max_val + 0.5)
    ax.set_ylim(-1, 2)

    # Main line
    ax.axhline(y=0, color="#333", linewidth=2)
    ax.annotate("", xy=(max_val + 0.3, 0), xytext=(max_val, 0),
                arrowprops=dict(arrowstyle="->", color="#333", lw=2))

    # Tick marks and labels
    for val in range(max_val + 1):
        ax.plot([val, val], [-0.12, 0.12], color="#333", linewidth=1.5)
        ax.text(val, -0.4, str(val), ha="center", va="top", fontsize=11)

    # Hops (arcs)
    for i in range(n_hops):
        x0 = start + i * hop_size
        x1 = x0 + hop_size
        color = KID_COLOR_CYCLE[i % len(KID_COLOR_CYCLE)]
        # Draw arc
        theta = np.linspace(0, np.pi, 50)
        cx = (x0 + x1) / 2
        r = hop_size / 2
        arc_x = cx + r * np.cos(theta)
        arc_y = 0.15 + r * np.sin(theta) * 0.6
        ax.plot(arc_x, arc_y, color=color, linewidth=3)
        # Arrowhead
        ax.annotate("", xy=(x1, 0.1), xytext=(x1 - 0.2, 0.3),
                    arrowprops=dict(arrowstyle="->", color=color, lw=2))
        # Label the hop
        ax.text(cx, r * 0.6 + 0.3, f"+{hop_size}", ha="center",
                fontsize=10, color=color, fontweight="bold")

    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    total = hop_size * n_hops
    ax.text(max_val / 2, -0.9,
            f"{n_hops} hops of {hop_size} = {total}",
            ha="center", fontsize=14, fontweight="bold", color="#333")

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)

    return fig, ax


def draw_place_value(number, ax=None, figsize=(10, 4), title=""):
    """
    Visualize place value with blocks (ones, tens, hundreds, thousands).
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    digits = [int(d) for d in str(number)]
    n_digits = len(digits)

    # Place names
    place_names = ["ones", "tens", "hundreds", "thousands", "ten thousands"]
    colors = [KID_COLORS["green"], KID_COLORS["blue"], KID_COLORS["orange"],
              KID_COLORS["purple"], KID_COLORS["red"]]

    col_width = 2.5
    total_width = n_digits * col_width

    for i, digit in enumerate(digits):
        place_idx = n_digits - 1 - i
        place_name = place_names[place_idx] if place_idx < len(place_names) else f"10^{place_idx}"
        color = colors[place_idx % len(colors)]
        x = i * col_width

        # Column header
        ax.text(x + col_width / 2 - 0.25, 2.5, place_name,
                ha="center", fontsize=11, fontweight="bold", color=color)

        # Big digit
        ax.text(x + col_width / 2 - 0.25, 1.5, str(digit),
                ha="center", fontsize=32, fontweight="bold", color=color)

        # Value
        value = digit * (10 ** place_idx)
        ax.text(x + col_width / 2 - 0.25, 0.3, f"= {value}",
                ha="center", fontsize=12, color="#333")

    ax.set_xlim(-0.5, total_width)
    ax.set_ylim(-0.5, 3.2)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)

    return fig, ax


def draw_division_sharing(total, n_groups, ax=None, figsize=(10, 5), title=""):
    """
    Visualize division as fair sharing: distribute `total` items into `n_groups` groups.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    per_group = total // n_groups
    remainder = total % n_groups

    group_width = max(per_group + 1.5, 3)
    total_width = n_groups * group_width

    for g in range(n_groups):
        color = KID_COLOR_CYCLE[g % len(KID_COLOR_CYCLE)]
        gx = g * group_width

        # Group container
        box = FancyBboxPatch(
            (gx - 0.4, -0.6),
            group_width - 0.4, 1.8,
            boxstyle="round,pad=0.1,rounding_size=0.2",
            facecolor=color, alpha=0.12, edgecolor=color, linewidth=2,
        )
        ax.add_patch(box)

        # Items in group
        for i in range(per_group):
            circ = Circle((gx + i * 0.8 + 0.2, 0.3), 0.3,
                          facecolor=color, edgecolor="#333", linewidth=1.5)
            ax.add_patch(circ)

        # Label
        ax.text(gx + (group_width - 0.4) / 2 - 0.2, -1.0,
                f"Group {g+1}: {per_group}", ha="center",
                fontsize=11, fontweight="bold", color=color)

    # Remainder
    if remainder > 0:
        rx = total_width + 0.3
        ax.text(rx, 0.3, "Left over:", fontsize=11, color="#E03131",
                fontweight="bold")
        for i in range(remainder):
            circ = Circle((rx + 1.3 + i * 0.8, 0.3), 0.3,
                          facecolor="#E03131", alpha=0.5,
                          edgecolor="#333", linewidth=1.5)
            ax.add_patch(circ)

    width_needed = total_width + (remainder * 0.9 + 2 if remainder else 0)
    ax.set_xlim(-1, width_needed)
    ax.set_ylim(-1.6, 1.6)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    eq = f"{total} ÷ {n_groups} = {per_group}"
    if remainder > 0:
        eq += f" R{remainder}"
    ax.text(width_needed / 2 - 0.5, -1.4, eq,
            ha="center", fontsize=16, fontweight="bold", color="#333")

    if title:
        ax.set_title(title, fontsize=15, fontweight="bold", pad=15)

    return fig, ax


def _split_place_value(n):
    """Split an integer into tens and ones parts for the area model.

    23 -> (20, 3), 145 -> (100, 40, 5), etc.
    Returns a list of place-value parts (largest to smallest).
    """
    parts = []
    digits = str(n)
    for i, d in enumerate(digits):
        place = 10 ** (len(digits) - 1 - i)
        val = int(d) * place
        if val > 0:
            parts.append(val)
    return parts


def draw_area_model(a, b, ax=None, figsize=(9, 7), title=""):
    """
    Visualize multi-digit multiplication as an area model.

    For 23 × 45, draws a rectangle split into (20+3) × (40+5) partial products.
    """
    a_parts = _split_place_value(a)
    b_parts = _split_place_value(b)

    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    # Normalize widths for display (so tens don't dwarf ones visually)
    def scale(v):
        # Take log-ish scale so 20 and 3 both visible
        return np.sqrt(v) + 1

    a_widths = [scale(p) for p in a_parts]
    b_widths = [scale(p) for p in b_parts]
    total_w = sum(b_widths)
    total_h = sum(a_widths)

    # Draw the grid of partial products
    y_cursor = 0
    for i, av in enumerate(a_parts):
        x_cursor = 0
        for j, bv in enumerate(b_parts):
            w = b_widths[j]
            h = a_widths[i]
            color = KID_COLOR_CYCLE[(i + j * len(a_parts)) % len(KID_COLOR_CYCLE)]
            rect = Rectangle((x_cursor, y_cursor), w, h,
                             facecolor=color, alpha=0.35,
                             edgecolor="#333", linewidth=2)
            ax.add_patch(rect)
            product = av * bv
            ax.text(x_cursor + w / 2, y_cursor + h / 2,
                    f"{av}×{bv}\n= {product}",
                    ha="center", va="center",
                    fontsize=13, fontweight="bold", color="#333")
            x_cursor += w
        y_cursor += a_widths[i]

    # Labels for the factors along the edges
    x_cursor = 0
    for j, bv in enumerate(b_parts):
        w = b_widths[j]
        ax.text(x_cursor + w / 2, total_h + 0.4, str(bv),
                ha="center", va="bottom", fontsize=16, fontweight="bold",
                color=KID_COLORS["red"])
        x_cursor += w

    y_cursor = 0
    for i, av in enumerate(a_parts):
        h = a_widths[i]
        ax.text(-0.4, y_cursor + h / 2, str(av),
                ha="right", va="center", fontsize=16, fontweight="bold",
                color=KID_COLORS["red"])
        y_cursor += h

    # Total sum at the bottom
    total = a * b
    partial_sum_str = " + ".join(str(av * bv) for av in a_parts for bv in b_parts)
    ax.text(total_w / 2, -0.8,
            f"{a} × {b} = {partial_sum_str} = {total}",
            ha="center", fontsize=13, fontweight="bold", color="#333")

    padding = 1
    ax.set_xlim(-padding * 1.5, total_w + padding * 0.5)
    ax.set_ylim(-padding * 1.5, total_h + padding)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=15, fontweight="bold", pad=15)

    return fig, ax


def long_division_steps(dividend, divisor):
    """
    Compute the step-by-step long division process.

    Returns a list of dicts with keys: 'digit', 'bring_down', 'multiplier',
    'subtract', 'remainder_so_far'. Useful for step_through widgets.
    """
    digits = str(dividend)
    current = 0
    steps = []
    quotient_so_far = ""
    for i, d in enumerate(digits):
        current = current * 10 + int(d)
        q_digit = current // divisor
        sub = q_digit * divisor
        current = current - sub
        quotient_so_far += str(q_digit)
        steps.append({
            "bring_down": int(d),
            "current": current + sub,  # before subtraction
            "q_digit": q_digit,
            "multiplier_product": sub,
            "remainder_after": current,
            "quotient_so_far": quotient_so_far.lstrip("0") or "0",
            "step_num": i + 1,
        })
    return steps


def draw_long_division(dividend, divisor, ax=None, figsize=(8, 5), title=""):
    """
    Render a long division layout (static, showing the final result
    with the bracket notation).
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    quotient = dividend // divisor
    remainder = dividend % divisor

    # Draw the "bracket" notation: divisor ) dividend with quotient on top
    ax.text(0.5, 0.8, str(quotient), fontsize=42, fontweight="bold",
            color=KID_COLORS["green"], ha="center")
    ax.text(0.1, 0.5, str(divisor), fontsize=32, fontweight="bold",
            color=KID_COLORS["red"], ha="right", va="center")
    # Bracket
    ax.plot([0.15, 0.15, 0.9], [0.4, 0.7, 0.7], color="#333", linewidth=3)
    ax.text(0.5, 0.5, str(dividend), fontsize=32, fontweight="bold",
            color="#333", ha="center", va="center")

    result_str = f"{dividend} ÷ {divisor} = {quotient}"
    if remainder > 0:
        result_str += f" R{remainder}"
    ax.text(0.5, 0.15, result_str, fontsize=18, fontweight="bold",
            color=KID_COLORS["blue"], ha="center")

    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=15, fontweight="bold", pad=15)

    return fig, ax


def multiples_of(n, how_many=10):
    """Return the first `how_many` multiples of n."""
    return [n * (i + 1) for i in range(how_many)]


def is_factor(divisor, n):
    """Check if divisor is a factor of n."""
    return divisor != 0 and n % divisor == 0


def list_factors(n):
    """Return a sorted list of all factors of n."""
    factors = []
    for i in range(1, n + 1):
        if n % i == 0:
            factors.append(i)
    return factors

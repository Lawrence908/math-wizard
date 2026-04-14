"""Probability and statistics helpers for secondary math."""

import random
from fractions import Fraction
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Circle, Rectangle

from mathcore.styles import KID_COLORS, KID_COLOR_CYCLE


def theoretical_probability(favorable, total):
    """Compute theoretical probability as a Fraction."""
    if total == 0:
        raise ValueError("total outcomes must be positive")
    return Fraction(favorable, total)


def experimental_probability(successes, trials):
    """Compute experimental probability (relative frequency) as a float."""
    if trials == 0:
        return 0.0
    return successes / trials


def draw_probability_spinner(outcomes, probabilities=None, ax=None,
                               figsize=(6, 6), title=""):
    """
    Draw a spinner-style pie chart for a set of outcomes.

    Parameters
    ----------
    outcomes : list of str
        Label for each outcome.
    probabilities : list of float, optional
        Weights for each outcome. If None, assumes equal probability.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    n = len(outcomes)
    if probabilities is None:
        probabilities = [1.0 / n] * n
    total = sum(probabilities)
    normalized = [p / total for p in probabilities]

    start = 90
    for i, (label, p) in enumerate(zip(outcomes, normalized)):
        span = p * 360
        color = KID_COLOR_CYCLE[i % len(KID_COLOR_CYCLE)]
        wedge = Wedge((0, 0), 1, start - span, start,
                      facecolor=color, alpha=0.5,
                      edgecolor="#333", linewidth=2)
        ax.add_patch(wedge)
        # Label in the middle of the wedge
        mid_angle = start - span / 2
        rad = np.radians(mid_angle)
        ax.text(0.6 * np.cos(rad), 0.6 * np.sin(rad),
                f"{label}\n{p:.0%}", ha="center", va="center",
                fontsize=11, fontweight="bold", color="#333")
        start -= span

    # Arrow/pointer at center
    ax.annotate("", xy=(0, 0.95), xytext=(0, 0),
                arrowprops=dict(arrowstyle="->", color="#333", lw=3))
    ax.plot(0, 0, "o", color="#333", markersize=10)

    ax.set_xlim(-1.3, 1.3)
    ax.set_ylim(-1.3, 1.3)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)

    return fig, ax


def draw_sample_space_grid(outcomes_a, outcomes_b, ax=None, figsize=(7, 7),
                             title="", highlight=None):
    """
    Draw a sample space grid for two independent events.

    E.g., rolling two dice: outcomes_a = outcomes_b = [1..6].
    Highlight a set of (a, b) tuples to show favorable outcomes.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    highlight = set(highlight or [])
    na = len(outcomes_a)
    nb = len(outcomes_b)

    for i, a in enumerate(outcomes_a):
        for j, b in enumerate(outcomes_b):
            is_highlighted = (a, b) in highlight
            color = KID_COLORS["yellow"] if is_highlighted else "white"
            alpha = 0.6 if is_highlighted else 1.0
            rect = Rectangle((j, na - 1 - i), 1, 1,
                             facecolor=color, alpha=alpha,
                             edgecolor="#666", linewidth=1)
            ax.add_patch(rect)
            ax.text(j + 0.5, na - 1 - i + 0.5, f"({a},{b})",
                    ha="center", va="center", fontsize=10,
                    color="#333")

    # Axis labels on outside
    for j, b in enumerate(outcomes_b):
        ax.text(j + 0.5, na + 0.3, str(b), ha="center",
                fontsize=13, fontweight="bold", color=KID_COLORS["red"])
    for i, a in enumerate(outcomes_a):
        ax.text(-0.3, na - 1 - i + 0.5, str(a), ha="center", va="center",
                fontsize=13, fontweight="bold", color=KID_COLORS["blue"])

    ax.set_xlim(-0.8, nb + 0.3)
    ax.set_ylim(-0.3, na + 0.8)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)

    return fig, ax


def simulate_coin_flips(n, p=0.5, seed=None):
    """Simulate n coin flips. Returns number of heads."""
    if seed is not None:
        random.seed(seed)
    heads = sum(1 for _ in range(n) if random.random() < p)
    return heads


def simulate_dice_rolls(n, sides=6, seed=None):
    """Simulate n dice rolls. Returns a list of outcomes."""
    if seed is not None:
        random.seed(seed)
    return [random.randint(1, sides) for _ in range(n)]


def draw_frequency_histogram(data, labels=None, ax=None, figsize=(8, 5),
                               color=None, title=""):
    """
    Draw a bar chart showing the frequency of each outcome in the data.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if color is None:
        color = KID_COLORS["blue"]

    # Count frequencies
    counts = {}
    for x in data:
        counts[x] = counts.get(x, 0) + 1

    if labels is None:
        labels = sorted(counts.keys())
    freqs = [counts.get(l, 0) for l in labels]

    x_pos = range(len(labels))
    ax.bar(x_pos, freqs, color=color, alpha=0.6,
           edgecolor=color, linewidth=2)

    for i, (label, freq) in enumerate(zip(labels, freqs)):
        ax.text(i, freq + max(freqs) * 0.02, str(freq),
                ha="center", fontsize=11, fontweight="bold", color="#333")

    ax.set_xticks(x_pos)
    ax.set_xticklabels([str(l) for l in labels])
    ax.set_ylabel("Frequency", fontsize=12)
    ax.grid(True, alpha=0.3, axis="y")

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)

    return fig, ax


def independent_probability(p_a, p_b):
    """Probability of two independent events both occurring: P(A and B) = P(A)*P(B)."""
    return p_a * p_b


def draw_probability_tree(first_options, second_options, first_probs,
                           second_probs, ax=None, figsize=(10, 6),
                           title=""):
    """
    Draw a probability tree diagram for two-stage events.

    Parameters
    ----------
    first_options : list of str
    second_options : list of str
    first_probs : list of float
    second_probs : list of float
        Assumed same for each first branch (for simplicity).
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    n1 = len(first_options)
    n2 = len(second_options)

    # Root
    ax.plot(0, 0, "o", color="#333", markersize=10)

    # First branches
    first_y_positions = np.linspace(n1 - 1, -(n1 - 1), n1)
    for i, (opt, p) in enumerate(zip(first_options, first_probs)):
        y = first_y_positions[i] * 1.5
        color = KID_COLOR_CYCLE[i % len(KID_COLOR_CYCLE)]
        ax.plot([0, 2], [0, y], color=color, linewidth=2)
        ax.plot(2, y, "o", color=color, markersize=10)
        ax.text(1, y / 2 + 0.15, f"P = {p:.2f}",
                ha="center", fontsize=10, color="#666", fontweight="bold")
        ax.text(2.15, y, opt, fontsize=12, va="center", fontweight="bold",
                color=color)

        # Second branches from this node
        for j, (opt2, p2) in enumerate(zip(second_options, second_probs)):
            y2_offset = (j - (n2 - 1) / 2) * 0.8
            y2 = y + y2_offset
            ax.plot([3, 5], [y, y2], color=color, linewidth=1.5,
                    alpha=0.7)
            ax.plot(5, y2, "o", color=color, markersize=7, alpha=0.7)
            ax.text(4, (y + y2) / 2 + 0.1, f"{p2:.2f}",
                    ha="center", fontsize=9, color="#666")
            joint = p * p2
            ax.text(5.2, y2, f"{opt2}: P = {joint:.3f}",
                    fontsize=10, va="center", color=color)

    ax.set_xlim(-0.5, 8)
    ax.set_ylim(-(n1) * 1.5 - 1, (n1) * 1.5 + 1)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)

    return fig, ax

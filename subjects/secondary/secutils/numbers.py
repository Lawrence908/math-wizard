"""Number theory helpers for secondary math: perfect squares, square roots, factoring."""

import math
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

from mathcore.styles import KID_COLORS, KID_COLOR_CYCLE


def is_perfect_square(n):
    """Check if n is a perfect square (n = k^2 for some whole number k)."""
    if n < 0:
        return False
    root = int(math.isqrt(n))
    return root * root == n


def perfect_squares_up_to(n):
    """Return a list of perfect squares up to (and including) n."""
    squares = []
    k = 1
    while k * k <= n:
        squares.append(k * k)
        k += 1
    return squares


def square_root_between(n):
    """
    For non-perfect-square n, return the two consecutive integers whose
    squares bracket n. Returns (lower, upper) where lower^2 < n < upper^2.
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if is_perfect_square(n):
        r = int(math.isqrt(n))
        return r, r
    lower = int(math.isqrt(n))
    return lower, lower + 1


def draw_perfect_square(n, ax=None, figsize=(6, 6), color=None, title=""):
    """
    Visualize n^2 as an n x n grid of dots, showing why it's called a 'square' number.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if color is None:
        color = KID_COLORS["blue"]

    for i in range(n):
        for j in range(n):
            circ = Circle((j, n - 1 - i), 0.38,
                          facecolor=color, edgecolor="#333", linewidth=1.5)
            ax.add_patch(circ)

    ax.set_xlim(-0.8, n - 0.2)
    ax.set_ylim(-1.5, n - 0.2)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    # Dimension labels
    ax.text(-0.6, n / 2 - 0.5, f"{n}", fontsize=18, fontweight="bold",
            ha="right", va="center", color="#666")
    ax.text(n / 2 - 0.5, -0.8, f"{n}", fontsize=18, fontweight="bold",
            ha="center", va="top", color="#666")
    ax.text(n / 2 - 0.5, -1.3, f"{n} x {n} = {n*n}",
            ha="center", fontsize=14, fontweight="bold", color="#333")

    if title:
        ax.set_title(title, fontsize=15, fontweight="bold", pad=15)

    return fig, ax


def draw_square_root_estimation(n, ax=None, figsize=(10, 3), title=""):
    """
    Show how sqrt(n) sits between two consecutive perfect square roots
    on a number line.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    lower, upper = square_root_between(n)
    # Use one step beyond on each side
    start = max(0, lower - 1)
    end = upper + 1

    ax.set_xlim(start - 0.5, end + 0.5)
    ax.set_ylim(-1.5, 1.5)
    ax.axhline(y=0, color="#333", linewidth=2)

    # Tick marks for each integer square
    for k in range(start, end + 1):
        ax.plot([k, k], [-0.15, 0.15], color="#333", linewidth=1.5)
        ax.text(k, -0.45, str(k), ha="center", va="top",
                fontsize=12, fontweight="bold", color="#666")
        # Show k^2 above
        ax.text(k, 0.35, f"{k}^2 = {k*k}", ha="center", va="bottom",
                fontsize=10, color=KID_COLORS["blue"], fontweight="bold")

    # Highlight the two bracketing integers with perfect squares
    if lower != upper:
        ax.plot(lower, 0, "o", color=KID_COLORS["green"], markersize=14,
                markeredgecolor="#333", markeredgewidth=2, zorder=5)
        ax.plot(upper, 0, "o", color=KID_COLORS["green"], markersize=14,
                markeredgecolor="#333", markeredgewidth=2, zorder=5)

        # Estimated sqrt(n) between them
        est = math.sqrt(n)
        ax.plot(est, 0, "o", color=KID_COLORS["red"], markersize=16,
                markeredgecolor="#333", markeredgewidth=2, zorder=6)
        ax.text(est, -0.85, f"sqrt({n}) ≈ {est:.2f}",
                ha="center", fontsize=12, fontweight="bold",
                color=KID_COLORS["red"])
        ax.text((lower + upper) / 2, 1.1,
                f"{lower} < sqrt({n}) < {upper}",
                ha="center", fontsize=13, fontweight="bold", color="#333")
    else:
        # Perfect square
        ax.plot(lower, 0, "o", color=KID_COLORS["green"], markersize=16,
                markeredgecolor="#333", markeredgewidth=2, zorder=5)
        ax.text(lower, -0.85, f"sqrt({n}) = {lower}",
                ha="center", fontsize=13, fontweight="bold",
                color=KID_COLORS["green"])

    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)

    return fig, ax


def prime_factorize(n):
    """
    Return a list of prime factors (with multiplicity).

    prime_factorize(12) -> [2, 2, 3]
    prime_factorize(100) -> [2, 2, 5, 5]
    """
    if n < 2:
        return []
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def square_root_by_factoring(n):
    """
    Compute sqrt(n) in simplest form using prime factorization.

    Returns a tuple (coefficient, radicand). For example:
    - sqrt(12) -> (2, 3) meaning 2 * sqrt(3)
    - sqrt(16) -> (4, 1) meaning 4 (perfect square)
    - sqrt(7)  -> (1, 7) meaning sqrt(7)
    """
    factors = prime_factorize(n)
    coefficient = 1
    radicand = 1
    # Count occurrences
    counts = {}
    for f in factors:
        counts[f] = counts.get(f, 0) + 1
    for f, count in counts.items():
        coefficient *= f ** (count // 2)
        if count % 2 == 1:
            radicand *= f
    return coefficient, radicand

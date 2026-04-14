"""Sequences and series helpers for grade 11 (BC Pre-Calculus 11)."""

import math
import numpy as np
import matplotlib.pyplot as plt
from fractions import Fraction

from mathcore.styles import KID_COLORS, KID_COLOR_CYCLE


# ---------------------------------------------------------------------------
# Generators
# ---------------------------------------------------------------------------

def arithmetic_sequence(a, d, n):
    """
    Generate the first n terms of an arithmetic sequence.

    Parameters
    ----------
    a : float
        First term.
    d : float
        Common difference.
    n : int
        Number of terms.

    Returns
    -------
    list of float
        Terms t_1, t_2, ..., t_n.
    """
    return [a + (k - 1) * d for k in range(1, n + 1)]


def geometric_sequence(a, r, n):
    """
    Generate the first n terms of a geometric sequence.

    Parameters
    ----------
    a : float
        First term.
    r : float
        Common ratio (must be non-zero).
    n : int
        Number of terms.

    Returns
    -------
    list of float
    """
    if r == 0:
        raise ValueError("Common ratio r cannot be zero")
    return [a * (r ** (k - 1)) for k in range(1, n + 1)]


def nth_term_arithmetic(a, d, n):
    """Return the nth term of an arithmetic sequence: t_n = a + (n-1)d."""
    return a + (n - 1) * d


def nth_term_geometric(a, r, n):
    """Return the nth term of a geometric sequence: t_n = a * r^(n-1)."""
    return a * (r ** (n - 1))


# ---------------------------------------------------------------------------
# Summation formulas
# ---------------------------------------------------------------------------

def arithmetic_series_sum(a, d=None, n=None, last=None):
    """
    Sum of the first n terms of an arithmetic series.

    Supports two forms:
      S_n = n/2 * (2a + (n-1)d)    [provide a, d, n]
      S_n = n/2 * (a + l)           [provide a, n, last]

    Parameters
    ----------
    a : float
        First term.
    d : float, optional
        Common difference.
    n : int
        Number of terms.
    last : float, optional
        Last (nth) term.

    Returns
    -------
    float
        Sum S_n.
    """
    if n is None:
        raise ValueError("n (number of terms) is required")
    if last is not None:
        return n / 2 * (a + last)
    if d is None:
        raise ValueError("Provide either d (common difference) or last (last term)")
    return n / 2 * (2 * a + (n - 1) * d)


def geometric_series_sum(a, r, n):
    """
    Sum of the first n terms of a geometric series.

    S_n = a * (1 - r^n) / (1 - r)  if r != 1
    S_n = a * n                      if r == 1

    Parameters
    ----------
    a : float
        First term.
    r : float
        Common ratio.
    n : int
        Number of terms.

    Returns
    -------
    float
    """
    if r == 1:
        return a * n
    return a * (1 - r ** n) / (1 - r)


def geometric_infinite_sum(a, r):
    """
    Sum of an infinite geometric series S = a / (1 - r).

    Only converges when |r| < 1.

    Parameters
    ----------
    a : float
        First term.
    r : float
        Common ratio (|r| < 1 required).

    Returns
    -------
    float
    """
    if abs(r) >= 1:
        raise ValueError(f"|r| must be < 1 for infinite series to converge (got r = {r})")
    return a / (1 - r)


# ---------------------------------------------------------------------------
# Step strings (for showing work)
# ---------------------------------------------------------------------------

def arithmetic_sequence_steps(a, d, n):
    """Return a list of explanation strings for finding t_n and S_n."""
    tn = nth_term_arithmetic(a, d, n)
    sn = arithmetic_series_sum(a, d=d, n=n)
    last = nth_term_arithmetic(a, d, n)
    return [
        f"Formula: t_n = a + (n - 1)d",
        f"Given: a = {a}, d = {d}, n = {n}",
        f"t_{n} = {a} + ({n} - 1) x {d}",
        f"t_{n} = {a} + {(n-1)*d} = {tn}",
        f"",
        f"Sum formula: S_n = n/2 x (a + t_n)",
        f"S_{n} = {n}/2 x ({a} + {last})",
        f"S_{n} = {n}/2 x {a + last} = {sn}",
    ]


def geometric_sequence_steps(a, r, n):
    """Return explanation strings for finding t_n and S_n of a geometric sequence."""
    tn = nth_term_geometric(a, r, n)
    sn = geometric_series_sum(a, r, n)
    return [
        f"Formula: t_n = a x r^(n-1)",
        f"Given: a = {a}, r = {r}, n = {n}",
        f"t_{n} = {a} x {r}^{n-1} = {tn:.4g}",
        f"",
        f"Sum formula: S_n = a(1 - r^n) / (1 - r)",
        f"S_{n} = {a}(1 - {r}^{n}) / (1 - {r})",
        f"S_{n} = {a}(1 - {r**n:.4g}) / {1 - r:.4g} = {sn:.4g}",
    ]


# ---------------------------------------------------------------------------
# Visualization
# ---------------------------------------------------------------------------

def draw_sequence(terms, seq_type="arithmetic", ax=None, figsize=(10, 4),
                  color=None, title=""):
    """
    Plot a sequence as a stem plot (dots on vertical lines from y=0).

    Parameters
    ----------
    terms : list of float
        Sequence values.
    seq_type : str
        "arithmetic" or "geometric" (affects color default).
    ax : Axes, optional
    figsize : tuple
    color : str, optional
    title : str
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if color is None:
        color = KID_COLORS["blue"] if seq_type == "arithmetic" else KID_COLORS["purple"]

    n = len(terms)
    x = np.arange(1, n + 1)
    y = np.array(terms)

    # Stems
    ax.vlines(x, 0, y, colors=color, linewidth=2, alpha=0.6)
    ax.plot(x, y, "o", color=color, markersize=10,
            markeredgecolor="#333", markeredgewidth=1.5, zorder=5)
    ax.axhline(0, color="#333", linewidth=1, linestyle="--", alpha=0.4)

    # Labels for each point
    for xi, yi in zip(x, y):
        va = "bottom" if yi >= 0 else "top"
        offset = max(abs(y)) * 0.04 if max(abs(y)) > 0 else 0.2
        ax.text(xi, yi + (offset if yi >= 0 else -offset),
                f"{yi:.3g}", ha="center", va=va,
                fontsize=10, fontweight="bold", color=color)

    ax.set_xlabel("Term number (n)", fontsize=12)
    ax.set_ylabel("Term value", fontsize=12)
    ax.set_xticks(x)
    ax.set_xticklabels([f"t{i}" for i in x])

    y_margin = max(abs(y)) * 0.25 if max(abs(y)) > 0 else 1
    ax.set_ylim(min(0, min(y)) - y_margin, max(y) + y_margin)

    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=12)

    return fig, ax


def draw_series_sum(terms, ax=None, figsize=(10, 5), color=None, title=""):
    """
    Visualize the cumulative sum (partial sums) of a sequence as a bar chart.

    Each bar shows S_k = t_1 + t_2 + ... + t_k.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if color is None:
        color = KID_COLORS["green"]

    n = len(terms)
    partial_sums = np.cumsum(terms)
    x = np.arange(1, n + 1)

    # Bar for each new term stacked on the cumulative sum
    cumulative = 0
    colors = KID_COLOR_CYCLE
    for i, (term, ps) in enumerate(zip(terms, partial_sums)):
        c = colors[i % len(colors)]
        ax.bar(i + 1, term, bottom=cumulative, color=c, alpha=0.7,
               edgecolor="#333", linewidth=1.5,
               label=f"t{i+1} = {term:.3g}")
        cumulative += term
        ax.text(i + 1, ps + (max(partial_sums) * 0.02),
                f"S{i+1} = {ps:.3g}", ha="center", va="bottom",
                fontsize=9, fontweight="bold", color="#333")

    ax.set_xlabel("Number of terms", fontsize=12)
    ax.set_ylabel("Cumulative sum", fontsize=12)
    ax.set_xticks(x)
    ax.set_xticklabels([f"n={i}" for i in x])
    ax.legend(loc="upper left", fontsize=9, ncol=min(n, 4))

    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=12)

    return fig, ax


def draw_arithmetic_vs_geometric(a, d, r, n, ax=None, figsize=(10, 5), title=""):
    """
    Plot arithmetic and geometric sequences side by side for comparison.

    Parameters
    ----------
    a : float
        First term (shared).
    d : float
        Common difference for arithmetic.
    r : float
        Common ratio for geometric.
    n : int
        Number of terms.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    arith = arithmetic_sequence(a, d, n)
    geo = geometric_sequence(a, r, n)
    x = np.arange(1, n + 1)

    ax.plot(x, arith, "o-", color=KID_COLORS["blue"], linewidth=2,
            markersize=9, label=f"Arithmetic: a={a}, d={d}")
    ax.plot(x, geo, "s--", color=KID_COLORS["orange"], linewidth=2,
            markersize=9, label=f"Geometric: a={a}, r={r}")

    ax.set_xlabel("Term number (n)", fontsize=12)
    ax.set_ylabel("Value", fontsize=12)
    ax.set_xticks(x)
    ax.legend(fontsize=11)

    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=12)

    return fig, ax


def identify_sequence_type(terms):
    """
    Determine if a list of terms is arithmetic, geometric, or neither.

    Returns a dict with keys: type, common_difference (or common_ratio), is_valid.
    """
    if len(terms) < 2:
        return {"type": "unknown", "is_valid": False}

    # Check arithmetic: constant differences
    diffs = [terms[i + 1] - terms[i] for i in range(len(terms) - 1)]
    if all(abs(d - diffs[0]) < 1e-9 for d in diffs):
        return {"type": "arithmetic", "common_difference": diffs[0], "is_valid": True}

    # Check geometric: constant ratios (avoid division by zero)
    if all(t != 0 for t in terms):
        ratios = [terms[i + 1] / terms[i] for i in range(len(terms) - 1)]
        if all(abs(r - ratios[0]) < 1e-9 for r in ratios):
            return {"type": "geometric", "common_ratio": ratios[0], "is_valid": True}

    return {"type": "neither", "is_valid": False}

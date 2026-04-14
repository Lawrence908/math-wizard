"""Descriptive statistics helpers (grade 7)."""

from collections import Counter
import numpy as np
import matplotlib.pyplot as plt

from mathcore.styles import KID_COLORS, KID_COLOR_CYCLE


def mean(data):
    """Compute the arithmetic mean (average)."""
    if not data:
        raise ValueError("Empty data set")
    return sum(data) / len(data)


def median(data):
    """Compute the median (middle value when sorted)."""
    if not data:
        raise ValueError("Empty data set")
    s = sorted(data)
    n = len(s)
    mid = n // 2
    if n % 2 == 0:
        return (s[mid - 1] + s[mid]) / 2
    return s[mid]


def mode(data):
    """
    Compute the mode(s) (most frequent value).

    Returns a list because there can be multiple modes.
    """
    if not data:
        raise ValueError("Empty data set")
    counts = Counter(data)
    max_count = max(counts.values())
    # If every value appears the same number of times, there's no mode
    if max_count == 1 and len(set(data)) == len(data):
        return []
    return sorted([v for v, c in counts.items() if c == max_count])


def data_range(data):
    """Compute the range (max - min)."""
    if not data:
        raise ValueError("Empty data set")
    return max(data) - min(data)


def all_stats(data):
    """Compute mean, median, mode, and range all at once."""
    return {
        "mean": mean(data),
        "median": median(data),
        "mode": mode(data),
        "range": data_range(data),
        "min": min(data),
        "max": max(data),
        "n": len(data),
    }


def draw_data_with_stats(data, ax=None, figsize=(11, 4), title=""):
    """
    Draw a dot plot of data with mean, median, and range marked.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    stats = all_stats(data)

    # Dot plot: stack dots at each value
    counts = Counter(data)
    for value, count in counts.items():
        for i in range(count):
            ax.plot(value, i * 0.3 + 0.15, "o",
                    color=KID_COLORS["blue"], markersize=14,
                    markeredgecolor="#333", markeredgewidth=1.5)

    # Vertical lines for mean and median
    ax.axvline(x=stats["mean"], color=KID_COLORS["red"],
               linewidth=2.5, linestyle="--",
               label=f"Mean = {stats['mean']:.2f}")
    ax.axvline(x=stats["median"], color=KID_COLORS["green"],
               linewidth=2.5, linestyle=":",
               label=f"Median = {stats['median']}")

    # Range indicator at top
    ax.annotate("", xy=(stats["max"], max(counts.values()) * 0.3 + 0.7),
                xytext=(stats["min"], max(counts.values()) * 0.3 + 0.7),
                arrowprops=dict(arrowstyle="<->", color="#666", lw=1.5))
    ax.text((stats["min"] + stats["max"]) / 2,
            max(counts.values()) * 0.3 + 0.9,
            f"Range = {stats['range']}",
            ha="center", fontsize=11, color="#666", fontweight="bold")

    mode_str = ", ".join(str(m) for m in stats["mode"]) if stats["mode"] else "None"
    ax.text(0.02, 0.97,
            f"Mode: {mode_str}\nN = {stats['n']}",
            transform=ax.transAxes, va="top",
            fontsize=11, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#f0f0f0",
                      edgecolor="#999"))

    min_val, max_val = min(data), max(data)
    padding = max(1, (max_val - min_val) * 0.15)
    ax.set_xlim(min_val - padding, max_val + padding)
    ax.set_ylim(0, max(counts.values()) * 0.3 + 1.2)
    ax.set_yticks([])
    ax.set_xlabel("Value", fontsize=11)
    ax.legend(loc="upper right", fontsize=10)

    for spine in ["top", "right", "left"]:
        ax.spines[spine].set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)

    return fig, ax


def draw_pie_chart(values, labels, ax=None, figsize=(7, 7), title=""):
    """
    Draw a circle graph (pie chart) showing values with labels.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    colors = KID_COLOR_CYCLE[:len(values)]
    wedges, texts, autotexts = ax.pie(
        values, labels=labels, colors=colors,
        autopct="%1.1f%%", startangle=90,
        textprops={"fontsize": 12, "fontweight": "bold"},
        wedgeprops={"edgecolor": "#333", "linewidth": 2},
    )
    for t in autotexts:
        t.set_color("white")
        t.set_fontsize(11)

    ax.set_aspect("equal")
    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)
    return fig, ax


def draw_bar_chart(values, labels, ax=None, figsize=(9, 5), title="",
                    colors=None):
    """Draw a simple bar chart with value labels on top."""
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if colors is None:
        colors = KID_COLOR_CYCLE[:len(values)]

    bars = ax.bar(labels, values, color=colors, edgecolor="#333", linewidth=1.5)
    for bar, v in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.1,
                str(v), ha="center", fontsize=12, fontweight="bold")

    ax.set_ylim(0, max(values) * 1.2)
    ax.grid(True, axis="y", alpha=0.3)
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)
    return fig, ax


def simple_probability(favorable, total):
    """
    Compute simple probability as (fraction, decimal, percent).

    Returns a dict with 'fraction' (tuple), 'decimal', and 'percent'.
    """
    from math import gcd
    if total == 0:
        raise ValueError("Total cannot be zero")
    g = gcd(favorable, total)
    return {
        "fraction": (favorable // g, total // g),
        "decimal": favorable / total,
        "percent": (favorable / total) * 100,
    }


def draw_spinner(sections, labels=None, ax=None, figsize=(6, 6),
                  title=""):
    """
    Draw a circular spinner divided into sections.

    sections: list of numbers representing section weights
    labels: optional labels for each section
    """
    if labels is None:
        labels = [str(i + 1) for i in range(len(sections))]
    fig, ax = draw_pie_chart(sections, labels, ax=ax, figsize=figsize,
                              title=title)

    # Add an arrow/pointer in the middle
    ax.annotate("", xy=(0, 0.7), xytext=(0, 0),
                arrowprops=dict(arrowstyle="->", color="#333", lw=3))
    ax.plot(0, 0, "o", color="#333", markersize=10)

    return fig, ax

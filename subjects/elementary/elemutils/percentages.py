"""Percentage visualization helpers for grade 6."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from math import gcd

from mathcore.styles import KID_COLORS


def percent_to_decimal(percent):
    """Convert percent to decimal. e.g., 25 → 0.25"""
    return percent / 100


def decimal_to_percent(decimal_value):
    """Convert decimal to percent. e.g., 0.25 → 25"""
    return decimal_value * 100


def percent_to_fraction(percent):
    """Convert percent to simplified fraction tuple. e.g., 25 → (1, 4)"""
    num = int(percent)
    den = 100
    # Handle fractional percents like 12.5
    if percent != num:
        # Multiply until integer
        scale = 1
        v = percent
        while v != int(v):
            v *= 10
            scale *= 10
        num = int(v)
        den = 100 * scale
    g = gcd(num, den)
    return num // g, den // g


def percent_of(percent, number):
    """Calculate percent% of number. e.g., 25% of 80 = 20."""
    return (percent / 100) * number


def what_percent(part, whole):
    """Calculate what percent part is of whole. e.g., 20 of 80 = 25%."""
    return (part / whole) * 100


def draw_percent_grid(percent, ax=None, figsize=(6, 6), color=None, title=""):
    """
    Visualize a percent as a 10x10 grid with that many squares shaded.

    e.g., 37% shades 37 out of 100 squares.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if color is None:
        color = KID_COLORS["orange"]

    n_shaded = int(round(percent))
    n_shaded = max(0, min(100, n_shaded))

    for i in range(10):
        for j in range(10):
            idx = i * 10 + j
            shaded = idx < n_shaded
            cell_color = color if shaded else "white"
            alpha = 0.7 if shaded else 1.0
            rect = Rectangle((j, 9 - i), 1, 1,
                             facecolor=cell_color, alpha=alpha,
                             edgecolor="#666", linewidth=0.8)
            ax.add_patch(rect)

    ax.set_xlim(-0.3, 10.3)
    ax.set_ylim(-1.3, 10.3)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    # Label
    ax.text(5, -0.8, f"{percent}% = {n_shaded}/100",
            ha="center", fontsize=16, fontweight="bold", color=color)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)

    return fig, ax


def draw_percent_bar(percent, ax=None, figsize=(12, 2), color=None, title=""):
    """
    Visualize a percent as a horizontal progress bar.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if color is None:
        color = KID_COLORS["green"]

    percent = max(0, min(100, percent))

    # Outline
    outline = Rectangle((0, 0), 10, 1, facecolor="white",
                        edgecolor="#333", linewidth=2)
    ax.add_patch(outline)

    # Filled portion
    fill = Rectangle((0, 0), 10 * percent / 100, 1,
                     facecolor=color, alpha=0.7,
                     edgecolor=color, linewidth=1.5)
    ax.add_patch(fill)

    # Percentage label
    ax.text(5, 1.5, f"{percent}%", ha="center", fontsize=18,
            fontweight="bold", color=color)

    # 0 and 100 markers
    ax.text(0, -0.4, "0%", ha="center", fontsize=10, color="#666")
    ax.text(10, -0.4, "100%", ha="center", fontsize=10, color="#666")

    ax.set_xlim(-1, 11)
    ax.set_ylim(-0.8, 2.3)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)

    return fig, ax


def percent_change(old_value, new_value):
    """
    Compute percent change from old to new.
    Positive = increase, negative = decrease.
    """
    if old_value == 0:
        raise ValueError("Cannot compute percent change from zero")
    return ((new_value - old_value) / old_value) * 100


def apply_discount(price, discount_percent):
    """Apply a discount. Returns the sale price."""
    return price * (1 - discount_percent / 100)


def apply_tax(price, tax_percent):
    """Apply tax to a price. Returns the total."""
    return price * (1 + tax_percent / 100)


def tip_amount(bill, tip_percent):
    """Calculate a tip amount."""
    return bill * (tip_percent / 100)


def draw_price_breakdown(original_price, discount_percent=0, tax_percent=0,
                         ax=None, figsize=(10, 3), title=""):
    """
    Visualize a price with discount and tax applied as a horizontal bar chart.
    """
    import matplotlib.pyplot as plt
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    after_discount = apply_discount(original_price, discount_percent)
    final = apply_tax(after_discount, tax_percent)
    tax = final - after_discount
    discount_amount = original_price - after_discount

    # Stages as horizontal bars
    stages = ["Original", f"After {discount_percent}% off", f"With {tax_percent}% tax"]
    values = [original_price, after_discount, final]
    colors = [KID_COLORS["blue"], KID_COLORS["orange"], KID_COLORS["green"]]

    y_positions = [2, 1, 0]
    for y, stage, value, color in zip(y_positions, stages, values, colors):
        ax.barh(y, value, color=color, alpha=0.6, edgecolor=color, linewidth=2)
        ax.text(value + 0.5, y, f"${value:.2f}",
                va="center", fontsize=13, fontweight="bold", color=color)
        ax.text(-0.5, y, stage, va="center", ha="right",
                fontsize=11, fontweight="bold")

    ax.set_xlim(-6, max(values) * 1.3)
    ax.set_ylim(-0.6, 2.6)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)

    return fig, ax

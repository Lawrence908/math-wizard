"""Decimal visualization helpers for elementary math (grade 5)."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch

from mathcore.styles import KID_COLORS, KID_COLOR_CYCLE


def draw_decimal_grid(decimal_value, ax=None, figsize=(6, 6), title=""):
    """
    Visualize a decimal (0 to 1) as a 10x10 grid with that fraction shaded.

    For example, 0.37 shades 37 out of 100 squares.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    # Clamp to [0, 1]
    val = max(0, min(1, decimal_value))
    n_shaded = int(round(val * 100))

    for i in range(10):
        for j in range(10):
            idx = i * 10 + j
            shaded = idx < n_shaded
            color = KID_COLORS["blue"] if shaded else "white"
            alpha = 0.6 if shaded else 1.0
            rect = Rectangle((j, 9 - i), 1, 1,
                             facecolor=color, alpha=alpha,
                             edgecolor="#666", linewidth=0.8)
            ax.add_patch(rect)

    ax.set_xlim(-0.3, 10.3)
    ax.set_ylim(-1.2, 10.3)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    # Label
    fraction_str = f"{n_shaded}/100"
    ax.text(5, -0.8,
            f"{decimal_value} = {fraction_str}",
            ha="center", fontsize=16, fontweight="bold", color=KID_COLORS["blue"])

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)

    return fig, ax


def draw_decimal_place_value(number, ax=None, figsize=(11, 4), title=""):
    """
    Visualize a decimal number showing each place value.

    Supports integers with optional decimal part (ones, tens, hundreds,
    tenths, hundredths, thousandths).
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    s = str(number)
    if "." in s:
        int_part, dec_part = s.split(".")
    else:
        int_part, dec_part = s, ""

    # Place names from left to right
    int_places = ["thousands", "hundreds", "tens", "ones"]
    dec_places = ["tenths", "hundredths", "thousandths"]

    colors = [KID_COLORS["purple"], KID_COLORS["red"], KID_COLORS["orange"],
              KID_COLORS["green"], KID_COLORS["blue"], KID_COLORS["teal"],
              KID_COLORS["pink"]]

    col_width = 2.5
    cursor = 0

    # Draw integer part
    int_digits = list(int_part)
    int_start_idx = len(int_places) - len(int_digits)
    for i, digit in enumerate(int_digits):
        place_idx = int_start_idx + i
        place_name = int_places[place_idx]
        color = colors[place_idx]
        x = cursor * col_width

        ax.text(x + col_width / 2 - 0.25, 2.8, place_name,
                ha="center", fontsize=10, fontweight="bold", color=color)
        ax.text(x + col_width / 2 - 0.25, 1.8, digit,
                ha="center", fontsize=32, fontweight="bold", color=color)

        # Numeric value
        place_value = 10 ** (len(int_digits) - 1 - i)
        val = int(digit) * place_value
        ax.text(x + col_width / 2 - 0.25, 0.6, f"= {val}",
                ha="center", fontsize=10, color="#333")
        cursor += 1

    # Decimal point
    if dec_part:
        x = cursor * col_width - 0.4
        ax.text(x, 1.8, ".", fontsize=42, fontweight="bold", color="#333",
                ha="center", va="center")
        cursor += 0.3

    # Draw decimal part
    for i, digit in enumerate(dec_part):
        if i >= len(dec_places):
            break
        place_name = dec_places[i]
        color = colors[len(int_places) + i]
        x = cursor * col_width

        ax.text(x + col_width / 2 - 0.25, 2.8, place_name,
                ha="center", fontsize=10, fontweight="bold", color=color)
        ax.text(x + col_width / 2 - 0.25, 1.8, digit,
                ha="center", fontsize=32, fontweight="bold", color=color)

        # Fractional value
        denom = 10 ** (i + 1)
        ax.text(x + col_width / 2 - 0.25, 0.6, f"= {digit}/{denom}",
                ha="center", fontsize=10, color="#333")
        cursor += 1

    ax.set_xlim(-0.5, cursor * col_width + 0.5)
    ax.set_ylim(-0.3, 3.5)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)

    return fig, ax


def draw_decimal_addition(d1, d2, ax=None, figsize=(8, 4), title=""):
    """
    Show decimal addition with aligned decimal points (column-addition style).
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    result = round(d1 + d2, 10)
    s1, s2, sr = f"{d1}", f"{d2}", f"{result}"

    # Align on decimal point
    def split(s):
        if "." in s:
            return s.split(".")
        return s, ""

    i1, f1 = split(s1)
    i2, f2 = split(s2)
    ir, fr = split(sr)

    max_int = max(len(i1), len(i2), len(ir))
    max_frac = max(len(f1), len(f2), len(fr))

    def pad(i, f):
        return i.rjust(max_int) + "." + f.ljust(max_frac, "0")

    row1 = pad(i1, f1)
    row2 = "+ " + pad(i2, f2)
    row3 = pad(ir, fr)

    # Draw as monospace with some styling
    ax.text(0.5, 0.8, row1, family="monospace", fontsize=24,
            ha="center", color=KID_COLORS["blue"], fontweight="bold")
    ax.text(0.5, 0.55, row2, family="monospace", fontsize=24,
            ha="center", color=KID_COLORS["red"], fontweight="bold")
    ax.plot([0.2, 0.8], [0.45, 0.45], color="#333", linewidth=2)
    ax.text(0.5, 0.22, row3, family="monospace", fontsize=24,
            ha="center", color=KID_COLORS["green"], fontweight="bold")

    ax.text(0.5, 0.05, f"{d1} + {d2} = {result}",
            ha="center", fontsize=12, color="#333", fontweight="bold")

    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)

    return fig, ax


def decimal_to_fraction(decimal_value, max_denominator=1000):
    """Convert a decimal to a simplified fraction (num, den)."""
    from fractions import Fraction
    f = Fraction(decimal_value).limit_denominator(max_denominator)
    return f.numerator, f.denominator


def fraction_to_decimal(numerator, denominator):
    """Convert a fraction to its decimal representation."""
    return numerator / denominator


def multiply_by_power_of_10(number, power):
    """
    Multiply a number by 10^power. Positive power shifts decimal right
    (bigger), negative power shifts it left (smaller).
    """
    return number * (10 ** power)

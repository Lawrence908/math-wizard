"""Geometry visualization helpers (area, perimeter, shapes) for grade 6."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon

from mathcore.styles import KID_COLORS, KID_COLOR_CYCLE


def draw_rectangle(width, height, ax=None, figsize=(8, 6), color=None,
                   title="", show_area=True):
    """
    Draw a labeled rectangle with base × height and area shown.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if color is None:
        color = KID_COLORS["blue"]

    rect = Rectangle((0, 0), width, height,
                     facecolor=color, alpha=0.3,
                     edgecolor=color, linewidth=3)
    ax.add_patch(rect)

    # Base label
    ax.annotate("", xy=(width, -0.5), xytext=(0, -0.5),
                arrowprops=dict(arrowstyle="<->", color="#666", lw=1.5))
    ax.text(width / 2, -0.9, f"base = {width}", ha="center",
            fontsize=13, fontweight="bold", color="#666")

    # Height label
    ax.annotate("", xy=(-0.5, height), xytext=(-0.5, 0),
                arrowprops=dict(arrowstyle="<->", color="#666", lw=1.5))
    ax.text(-0.9, height / 2, f"height = {height}", ha="center",
            va="center", fontsize=13, fontweight="bold", color="#666",
            rotation=90)

    if show_area:
        area = width * height
        ax.text(width / 2, height / 2, f"Area = {area}",
                ha="center", va="center", fontsize=16,
                fontweight="bold", color="#333")

    padding = max(width, height) * 0.2
    ax.set_xlim(-padding * 2, width + padding)
    ax.set_ylim(-padding * 2, height + padding)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)

    return fig, ax


def draw_triangle(base, height, ax=None, figsize=(8, 6), color=None,
                   title="", show_area=True, shape="right"):
    """
    Draw a labeled triangle with base × height and area shown.

    shape: 'right' (right triangle) or 'iso' (isosceles).
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if color is None:
        color = KID_COLORS["green"]

    if shape == "right":
        vertices = np.array([[0, 0], [base, 0], [0, height]])
    else:
        vertices = np.array([[0, 0], [base, 0], [base / 2, height]])

    tri = Polygon(vertices, facecolor=color, alpha=0.3,
                  edgecolor=color, linewidth=3)
    ax.add_patch(tri)

    # Base label
    ax.annotate("", xy=(base, -0.5), xytext=(0, -0.5),
                arrowprops=dict(arrowstyle="<->", color="#666", lw=1.5))
    ax.text(base / 2, -0.9, f"base = {base}", ha="center",
            fontsize=13, fontweight="bold", color="#666")

    # Height label (dashed line)
    if shape == "right":
        apex_x = 0
    else:
        apex_x = base / 2
    ax.plot([apex_x, apex_x], [0, height], color="#666",
            linewidth=1.5, linestyle="--")
    ax.annotate("", xy=(apex_x - 0.5, height), xytext=(apex_x - 0.5, 0),
                arrowprops=dict(arrowstyle="<->", color="#666", lw=1.5))
    ax.text(apex_x - 0.9, height / 2, f"height = {height}",
            ha="center", va="center", fontsize=13,
            fontweight="bold", color="#666", rotation=90)

    if show_area:
        area = 0.5 * base * height
        centroid = vertices.mean(axis=0)
        ax.text(centroid[0], centroid[1] * 0.55,
                f"Area = {area:.1f}\n= 1/2 × base × height",
                ha="center", va="center", fontsize=13,
                fontweight="bold", color="#333")

    padding = max(base, height) * 0.25
    ax.set_xlim(-padding * 2, base + padding)
    ax.set_ylim(-padding * 2, height + padding)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)

    return fig, ax


def draw_parallelogram(base, height, skew=1.5, ax=None, figsize=(8, 6),
                        color=None, title="", show_area=True):
    """
    Draw a labeled parallelogram with base × height and area shown.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if color is None:
        color = KID_COLORS["purple"]

    vertices = np.array([
        [0, 0],
        [base, 0],
        [base + skew, height],
        [skew, height],
    ])
    par = Polygon(vertices, facecolor=color, alpha=0.3,
                  edgecolor=color, linewidth=3)
    ax.add_patch(par)

    # Base label
    ax.annotate("", xy=(base, -0.5), xytext=(0, -0.5),
                arrowprops=dict(arrowstyle="<->", color="#666", lw=1.5))
    ax.text(base / 2, -0.9, f"base = {base}", ha="center",
            fontsize=13, fontweight="bold", color="#666")

    # Height label (vertical dashed line on the left side)
    ax.plot([skew, skew], [0, height], color="#666",
            linewidth=1.5, linestyle="--")
    ax.annotate("", xy=(skew - 0.5, height), xytext=(skew - 0.5, 0),
                arrowprops=dict(arrowstyle="<->", color="#666", lw=1.5))
    ax.text(skew - 0.9, height / 2, f"height = {height}",
            ha="center", va="center", fontsize=13,
            fontweight="bold", color="#666", rotation=90)

    if show_area:
        area = base * height
        centroid = vertices.mean(axis=0)
        ax.text(centroid[0], centroid[1],
                f"Area = {area}\n= base × height",
                ha="center", va="center", fontsize=13,
                fontweight="bold", color="#333")

    padding = max(base + skew, height) * 0.2
    ax.set_xlim(-padding * 2, base + skew + padding)
    ax.set_ylim(-padding * 2, height + padding)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)

    return fig, ax


def rectangle_area(width, height):
    """Compute rectangle area."""
    return width * height


def triangle_area(base, height):
    """Compute triangle area."""
    return 0.5 * base * height


def parallelogram_area(base, height):
    """Compute parallelogram area."""
    return base * height


def perimeter_rectangle(width, height):
    """Compute rectangle perimeter."""
    return 2 * (width + height)


def draw_cartesian_plane(points=None, labels=None, ax=None, grid_range=10,
                         figsize=(7, 7), title=""):
    """
    Draw a four-quadrant Cartesian plane with optional plotted points.

    Parameters
    ----------
    points : list of (x, y) tuples, optional
    labels : list of str, optional
        Labels for each point.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    ax.set_xlim(-grid_range, grid_range)
    ax.set_ylim(-grid_range, grid_range)
    ax.set_aspect("equal")

    # Grid with light lines
    ax.grid(True, which="major", alpha=0.3, linestyle="-", linewidth=0.5)
    ax.set_xticks(range(-grid_range, grid_range + 1))
    ax.set_yticks(range(-grid_range, grid_range + 1))

    # Axes with arrows
    ax.axhline(y=0, color="#333", linewidth=1.5, zorder=1)
    ax.axvline(x=0, color="#333", linewidth=1.5, zorder=1)
    ax.annotate("", xy=(grid_range, 0), xytext=(grid_range - 0.5, 0),
                arrowprops=dict(arrowstyle="->", color="#333", lw=1.5))
    ax.annotate("", xy=(0, grid_range), xytext=(0, grid_range - 0.5),
                arrowprops=dict(arrowstyle="->", color="#333", lw=1.5))
    ax.annotate("", xy=(-grid_range, 0), xytext=(-grid_range + 0.5, 0),
                arrowprops=dict(arrowstyle="->", color="#333", lw=1.5))
    ax.annotate("", xy=(0, -grid_range), xytext=(0, -grid_range + 0.5),
                arrowprops=dict(arrowstyle="->", color="#333", lw=1.5))

    # Axis labels
    ax.text(grid_range - 0.3, -0.5, "x", fontsize=14, fontweight="bold")
    ax.text(0.3, grid_range - 0.3, "y", fontsize=14, fontweight="bold")

    # Quadrant labels (light)
    offset = grid_range * 0.6
    ax.text(offset, offset, "Q I", fontsize=14, color="#aaa",
            ha="center", style="italic")
    ax.text(-offset, offset, "Q II", fontsize=14, color="#aaa",
            ha="center", style="italic")
    ax.text(-offset, -offset, "Q III", fontsize=14, color="#aaa",
            ha="center", style="italic")
    ax.text(offset, -offset, "Q IV", fontsize=14, color="#aaa",
            ha="center", style="italic")

    # Plot points
    if points:
        for i, (x, y) in enumerate(points):
            color = KID_COLOR_CYCLE[i % len(KID_COLOR_CYCLE)]
            ax.plot(x, y, "o", color=color, markersize=12,
                    markeredgecolor="#333", markeredgewidth=1.5, zorder=5)
            label_text = labels[i] if labels and i < len(labels) else f"({x},{y})"
            ax.text(x + 0.3, y + 0.3, label_text, fontsize=11,
                    color=color, fontweight="bold")

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)

    return fig, ax


def draw_circle(radius, ax=None, figsize=(7, 7), color=None,
                 title="", show_properties=True):
    """
    Draw a labeled circle showing radius, diameter, circumference, and area.
    """
    from matplotlib.patches import Circle as MplCircle
    import math

    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if color is None:
        color = KID_COLORS["blue"]

    # Circle
    circ = MplCircle((0, 0), radius, facecolor=color, alpha=0.25,
                     edgecolor=color, linewidth=3)
    ax.add_patch(circ)

    # Center dot
    ax.plot(0, 0, "o", color=color, markersize=6)

    # Radius line (to the right)
    ax.plot([0, radius], [0, 0], color=KID_COLORS["red"], linewidth=2.5)
    ax.text(radius / 2, -0.15 * radius, f"r = {radius}",
            ha="center", fontsize=12, color=KID_COLORS["red"],
            fontweight="bold")

    # Diameter line (dashed, horizontal across)
    ax.plot([-radius, radius], [0, 0], color=KID_COLORS["purple"],
            linewidth=1.5, linestyle="--", alpha=0.5)

    if show_properties:
        diameter = 2 * radius
        circumference = 2 * math.pi * radius
        area = math.pi * radius ** 2

        info_text = (f"Diameter d = 2r = {diameter}\n"
                     f"Circumference C = 2πr ≈ {circumference:.2f}\n"
                     f"Area A = πr² ≈ {area:.2f}")
        ax.text(0, -radius * 1.5, info_text,
                ha="center", va="top", fontsize=12,
                fontweight="bold", color="#333",
                bbox=dict(boxstyle="round,pad=0.5", facecolor="#f0f0f0",
                          edgecolor="#999"))

    padding = radius * 0.5
    ax.set_xlim(-radius - padding, radius + padding)
    ax.set_ylim(-radius - padding * 2.5, radius + padding)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)

    return fig, ax


def circle_area(radius):
    """Compute area of a circle (πr²)."""
    import math
    return math.pi * radius ** 2


def circle_circumference(radius):
    """Compute circumference of a circle (2πr)."""
    import math
    return 2 * math.pi * radius


def circle_diameter(radius):
    """Compute diameter of a circle (2r)."""
    return 2 * radius


def volume_rectangular_prism(length, width, height):
    """Compute volume of a rectangular prism."""
    return length * width * height

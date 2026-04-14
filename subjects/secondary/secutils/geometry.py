"""Geometry helpers for secondary math: Pythagorean, 3D shapes, surface area, volume."""

import math
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, FancyArrowPatch
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from mathcore.styles import KID_COLORS


def draw_right_triangle(a, b, ax=None, figsize=(7, 6), title="",
                         show_hypotenuse=True, label_sides=True):
    """
    Draw a right triangle with legs a, b and labeled sides.
    Shows a right-angle marker at the corner.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    c = math.sqrt(a * a + b * b)

    vertices = np.array([[0, 0], [a, 0], [0, b]])
    tri = Polygon(vertices, facecolor=KID_COLORS["blue"], alpha=0.25,
                  edgecolor=KID_COLORS["blue"], linewidth=3)
    ax.add_patch(tri)

    # Right angle marker
    marker_size = min(a, b) * 0.12
    ax.plot([marker_size, marker_size, 0],
            [0, marker_size, marker_size],
            color="#333", linewidth=2)

    if label_sides:
        ax.text(a / 2, -a * 0.08, f"a = {a}", ha="center",
                fontsize=13, fontweight="bold", color=KID_COLORS["red"])
        ax.text(-b * 0.12, b / 2, f"b = {b}", ha="center", va="center",
                fontsize=13, fontweight="bold", color=KID_COLORS["green"],
                rotation=90)
        if show_hypotenuse:
            c_str = f"c = {c:.2f}" if c != int(c) else f"c = {int(c)}"
            ax.text(a / 2 + 0.2, b / 2 + 0.2, c_str,
                    fontsize=13, fontweight="bold",
                    color=KID_COLORS["purple"],
                    rotation=math.degrees(math.atan2(b, -a)))

    padding = max(a, b) * 0.2
    ax.set_xlim(-padding * 1.5, a + padding)
    ax.set_ylim(-padding * 1.5, b + padding)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)

    return fig, ax


def draw_pythagorean_squares(a, b, ax=None, figsize=(10, 10), title=""):
    """
    Visualize the Pythagorean theorem: a right triangle with squares
    on each side showing a^2 + b^2 = c^2.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    c = math.sqrt(a * a + b * b)

    # Triangle at origin with legs on axes
    tri = Polygon([[0, 0], [a, 0], [0, b]],
                  facecolor=KID_COLORS["yellow"], alpha=0.4,
                  edgecolor="#333", linewidth=2)
    ax.add_patch(tri)

    # Square on side a (below, along x-axis)
    sq_a = Rectangle((0, -a), a, a,
                     facecolor=KID_COLORS["red"], alpha=0.35,
                     edgecolor=KID_COLORS["red"], linewidth=2)
    ax.add_patch(sq_a)
    ax.text(a / 2, -a / 2, f"a^2\n= {a*a}", ha="center", va="center",
            fontsize=14, fontweight="bold", color="#333")

    # Square on side b (left, along y-axis)
    sq_b = Rectangle((-b, 0), b, b,
                     facecolor=KID_COLORS["green"], alpha=0.35,
                     edgecolor=KID_COLORS["green"], linewidth=2)
    ax.add_patch(sq_b)
    ax.text(-b / 2, b / 2, f"b^2\n= {b*b}", ha="center", va="center",
            fontsize=14, fontweight="bold", color="#333")

    # Square on hypotenuse c (rotated)
    # Hypotenuse goes from (a, 0) to (0, b)
    # Perpendicular direction (outward from triangle)
    hyp_dx = -b
    hyp_dy = -a
    hyp_len = math.sqrt(hyp_dx * hyp_dx + hyp_dy * hyp_dy)
    ux = hyp_dx / hyp_len
    uy = hyp_dy / hyp_len
    # Rotate 90 to get outward normal
    nx, ny = uy, -ux
    # Build square vertices
    p1 = np.array([a, 0])
    p2 = np.array([0, b])
    p3 = p2 + np.array([nx, ny]) * c
    p4 = p1 + np.array([nx, ny]) * c
    sq_c = Polygon([p1, p2, p3, p4],
                   facecolor=KID_COLORS["blue"], alpha=0.35,
                   edgecolor=KID_COLORS["blue"], linewidth=2)
    ax.add_patch(sq_c)

    center_c = (p1 + p2 + p3 + p4) / 4
    c2_str = f"c^2\n= {int(c*c) if (c*c) == int(c*c) else c*c:.1f}"
    ax.text(center_c[0], center_c[1], c2_str,
            ha="center", va="center", fontsize=14, fontweight="bold",
            color="#333")

    # Equation banner
    c_val = int(c) if c == int(c) else round(c, 2)
    eq_str = f"{a}^2 + {b}^2 = c^2  →  {a*a} + {b*b} = {int(c*c) if (c*c) == int(c*c) else round(c*c, 2)}  →  c = {c_val}"
    ax.text(0, max(b, a) + max(a, b) * 1.2, eq_str, ha="center",
            fontsize=13, fontweight="bold", color="#333")

    # Limits
    max_dim = max(a, b, c) * 1.3
    ax.set_xlim(-b - max_dim * 0.2, a + max_dim * 0.5)
    ax.set_ylim(-a - max_dim * 0.2, b + max_dim * 0.5)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=15, fontweight="bold", pad=15)

    return fig, ax


def pythagorean(a=None, b=None, c=None):
    """
    Solve for the missing side of a right triangle.

    Provide any two of a, b, c and the third is computed.
    c is always the hypotenuse.
    """
    if c is None:
        if a is None or b is None:
            raise ValueError("Must provide two sides")
        return math.sqrt(a * a + b * b)
    if a is None:
        if b is None:
            raise ValueError("Must provide two sides")
        if c * c - b * b < 0:
            raise ValueError("Invalid triangle: c must be the hypotenuse")
        return math.sqrt(c * c - b * b)
    if b is None:
        if c * c - a * a < 0:
            raise ValueError("Invalid triangle: c must be the hypotenuse")
        return math.sqrt(c * c - a * a)
    return None


def verify_pythagorean(a, b, c, tolerance=1e-6):
    """Check if a, b, c form a right triangle (a^2 + b^2 = c^2)."""
    return abs(a * a + b * b - c * c) < tolerance


def draw_rectangular_prism(length, width, height, ax=None, figsize=(8, 6),
                            color=None, title=""):
    """Draw a 3D rectangular prism with dimensions labeled."""
    if color is None:
        color = KID_COLORS["blue"]

    if ax is None:
        fig = plt.figure(figsize=figsize)
        ax = fig.add_subplot(111, projection="3d")
    else:
        fig = ax.figure

    l, w, h = length, width, height

    vertices = np.array([
        [0, 0, 0], [l, 0, 0], [l, w, 0], [0, w, 0],
        [0, 0, h], [l, 0, h], [l, w, h], [0, w, h],
    ])

    faces = [
        [vertices[0], vertices[1], vertices[2], vertices[3]],  # bottom
        [vertices[4], vertices[5], vertices[6], vertices[7]],  # top
        [vertices[0], vertices[1], vertices[5], vertices[4]],  # front
        [vertices[2], vertices[3], vertices[7], vertices[6]],  # back
        [vertices[1], vertices[2], vertices[6], vertices[5]],  # right
        [vertices[0], vertices[3], vertices[7], vertices[4]],  # left
    ]

    poly = Poly3DCollection(faces, alpha=0.35, facecolor=color,
                             edgecolor="#333", linewidth=2)
    ax.add_collection3d(poly)

    ax.set_xlim(0, max(l, w, h) * 1.1)
    ax.set_ylim(0, max(l, w, h) * 1.1)
    ax.set_zlim(0, max(l, w, h) * 1.1)
    ax.set_xlabel(f"length = {l}")
    ax.set_ylabel(f"width = {w}")
    ax.set_zlabel(f"height = {h}")

    sa = surface_area_rectangular_prism(l, w, h)
    v = volume_rectangular_prism(l, w, h)
    full_title = title if title else f"Prism: SA = {sa}, V = {v}"
    ax.set_title(full_title, fontsize=13, fontweight="bold")

    return fig, ax


def draw_cylinder(radius, height, ax=None, figsize=(7, 7), color=None,
                   title="", resolution=40):
    """Draw a 3D cylinder with dimensions labeled."""
    if color is None:
        color = KID_COLORS["green"]

    if ax is None:
        fig = plt.figure(figsize=figsize)
        ax = fig.add_subplot(111, projection="3d")
    else:
        fig = ax.figure

    theta = np.linspace(0, 2 * np.pi, resolution)
    z_vals = np.linspace(0, height, 2)
    theta_grid, z_grid = np.meshgrid(theta, z_vals)
    x_grid = radius * np.cos(theta_grid)
    y_grid = radius * np.sin(theta_grid)

    ax.plot_surface(x_grid, y_grid, z_grid, color=color, alpha=0.4,
                    edgecolor="#666", linewidth=0.5)

    # Top and bottom circles
    circle_x = radius * np.cos(theta)
    circle_y = radius * np.sin(theta)
    ax.plot(circle_x, circle_y, 0, color="#333", linewidth=2)
    ax.plot(circle_x, circle_y, height, color="#333", linewidth=2)

    ax.set_xlim(-radius * 1.2, radius * 1.2)
    ax.set_ylim(-radius * 1.2, radius * 1.2)
    ax.set_zlim(0, height * 1.1)
    ax.set_xlabel(f"radius = {radius}")
    ax.set_zlabel(f"height = {height}")

    sa = surface_area_cylinder(radius, height)
    v = volume_cylinder(radius, height)
    full_title = title if title else f"Cylinder: SA ≈ {sa:.1f}, V ≈ {v:.1f}"
    ax.set_title(full_title, fontsize=13, fontweight="bold")

    return fig, ax


def surface_area_rectangular_prism(length, width, height):
    """SA = 2(lw + lh + wh)"""
    return 2 * (length * width + length * height + width * height)


def volume_rectangular_prism(length, width, height):
    """V = l * w * h"""
    return length * width * height


def surface_area_cylinder(radius, height):
    """SA = 2*pi*r^2 + 2*pi*r*h"""
    return 2 * math.pi * radius * radius + 2 * math.pi * radius * height


def volume_cylinder(radius, height):
    """V = pi * r^2 * h"""
    return math.pi * radius * radius * height


def draw_prism_net(length, width, height, ax=None, figsize=(10, 8),
                    color=None, title=""):
    """
    Draw the unfolded net of a rectangular prism (6 rectangles laid flat).
    Useful for showing surface area as a sum of faces.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if color is None:
        color = KID_COLORS["orange"]

    l, w, h = length, width, height

    # Cross-shaped net layout:
    #           [top: l x w]
    # [left: h x w][bottom: l x w][right: h x w][back: l x w extra? ]
    #           [front: l x h]
    #           [back: l x w]

    # Simpler layout:
    #              [top l x w]
    # [left h x w] [bottom l x w] [right h x w]
    #              [front l x h]
    #              [back l x w]

    offset_x = h  # left strip width
    offset_y = h  # bottom strip height (front rectangle)

    # Bottom face (center)
    ax.add_patch(Rectangle((offset_x, offset_y), l, w,
                            facecolor=color, alpha=0.4,
                            edgecolor="#333", linewidth=2))
    ax.text(offset_x + l / 2, offset_y + w / 2, f"bottom\n{l} × {w}",
            ha="center", va="center", fontsize=10, fontweight="bold")

    # Top face (above bottom)
    ax.add_patch(Rectangle((offset_x, offset_y + w + 0.3), l, w,
                            facecolor=color, alpha=0.4,
                            edgecolor="#333", linewidth=2))
    ax.text(offset_x + l / 2, offset_y + w + 0.3 + w / 2, f"top\n{l} × {w}",
            ha="center", va="center", fontsize=10, fontweight="bold")

    # Left face
    ax.add_patch(Rectangle((0, offset_y), h, w,
                            facecolor=color, alpha=0.4,
                            edgecolor="#333", linewidth=2))
    ax.text(h / 2, offset_y + w / 2, f"left\n{h} × {w}",
            ha="center", va="center", fontsize=10, fontweight="bold")

    # Right face
    ax.add_patch(Rectangle((offset_x + l + 0.3, offset_y), h, w,
                            facecolor=color, alpha=0.4,
                            edgecolor="#333", linewidth=2))
    ax.text(offset_x + l + 0.3 + h / 2, offset_y + w / 2, f"right\n{h} × {w}",
            ha="center", va="center", fontsize=10, fontweight="bold")

    # Front face (below bottom)
    ax.add_patch(Rectangle((offset_x, 0), l, h,
                            facecolor=color, alpha=0.4,
                            edgecolor="#333", linewidth=2))
    ax.text(offset_x + l / 2, h / 2, f"front\n{l} × {h}",
            ha="center", va="center", fontsize=10, fontweight="bold")

    sa = surface_area_rectangular_prism(l, w, h)
    ax.text((offset_x + l) / 2 + h / 2, -h / 2 - 0.5,
            f"Total surface area = {sa}",
            ha="center", fontsize=13, fontweight="bold", color="#333")

    ax.set_xlim(-0.5, offset_x + l + h + 1)
    ax.set_ylim(-h - 1, offset_y + w * 2 + 1)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)

    return fig, ax

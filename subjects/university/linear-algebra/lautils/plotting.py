"""Common plotting utilities for linear algebra visualizations."""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyArrowPatch
from IPython.display import display, HTML


def setup_2d_axes(ax=None, grid_range=5, title="", figsize=(6, 6)):
    """Create or configure 2D axes with origin-centered grid."""
    if ax is None:
        fig, ax = plt.subplots(1, 1, figsize=figsize)
    else:
        fig = ax.figure

    ax.set_xlim(-grid_range, grid_range)
    ax.set_ylim(-grid_range, grid_range)
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.3)
    ax.axhline(y=0, color="k", linewidth=0.5)
    ax.axvline(x=0, color="k", linewidth=0.5)
    if title:
        ax.set_title(title)
    return fig, ax


def plot_vectors_2d(vectors, labels=None, colors=None, ax=None,
                    grid_range=5, title="", figsize=(6, 6), origin=None):
    """
    Plot 2D vectors as arrows from the origin (or custom origins).

    Parameters
    ----------
    vectors : list of array-like
        Each element is [x, y].
    labels : list of str, optional
        Labels for each vector.
    colors : list of str, optional
        Colors for each vector.
    origin : array-like or list of array-like, optional
        Origin(s) for the arrows. If a single [x, y], all arrows start there.
        If a list, each arrow gets its own origin.
    """
    fig, ax = setup_2d_axes(ax, grid_range, title, figsize)

    default_colors = ["#2196F3", "#F44336", "#4CAF50", "#FF9800", "#9C27B0",
                      "#00BCD4", "#E91E63", "#8BC34A"]
    if colors is None:
        colors = default_colors
    if labels is None:
        labels = [None] * len(vectors)

    for i, v in enumerate(vectors):
        v = np.asarray(v, dtype=float)
        color = colors[i % len(colors)]
        label = labels[i] if i < len(labels) else None

        if origin is not None:
            orig = np.asarray(origin)
            if orig.ndim == 2:
                orig = orig[i]
        else:
            orig = np.array([0.0, 0.0])

        ax.annotate(
            "", xy=orig + v, xytext=orig,
            arrowprops=dict(arrowstyle="->,head_width=0.3,head_length=0.2",
                            color=color, lw=2),
        )
        if label:
            offset = v / (np.linalg.norm(v) + 1e-10) * 0.3
            ax.text(orig[0] + v[0] + offset[0], orig[1] + v[1] + offset[1],
                    label, fontsize=12, color=color, fontweight="bold",
                    ha="center", va="center")

    return fig, ax


def plot_grid_2d(ax, matrix=None, grid_range=4, color="#2196F3", alpha=0.3,
                 n_lines=9):
    """
    Draw a 2D grid, optionally transformed by a matrix.

    Parameters
    ----------
    matrix : 2x2 array-like, optional
        If provided, the grid lines are transformed by this matrix.
    """
    t = np.linspace(-grid_range, grid_range, 200)
    lines_at = np.linspace(-grid_range, grid_range, n_lines)

    for val in lines_at:
        # Vertical lines (x = val)
        pts_v = np.array([np.full_like(t, val), t])
        # Horizontal lines (y = val)
        pts_h = np.array([t, np.full_like(t, val)])

        if matrix is not None:
            M = np.asarray(matrix, dtype=float)
            pts_v = M @ pts_v
            pts_h = M @ pts_h

        ax.plot(pts_v[0], pts_v[1], color=color, alpha=alpha, linewidth=0.8)
        ax.plot(pts_h[0], pts_h[1], color=color, alpha=alpha, linewidth=0.8)


def plot_basis_vectors(ax, matrix=None, labels=("e1", "e2")):
    """Draw the standard basis vectors, optionally transformed."""
    e1 = np.array([1.0, 0.0])
    e2 = np.array([0.0, 1.0])

    if matrix is not None:
        M = np.asarray(matrix, dtype=float)
        e1 = M @ e1
        e2 = M @ e2

    ax.annotate("", xy=e1, xytext=[0, 0],
                arrowprops=dict(arrowstyle="->,head_width=0.3,head_length=0.2",
                                color="#F44336", lw=2.5))
    ax.annotate("", xy=e2, xytext=[0, 0],
                arrowprops=dict(arrowstyle="->,head_width=0.3,head_length=0.2",
                                color="#2196F3", lw=2.5))
    ax.text(e1[0] + 0.2, e1[1] - 0.3, labels[0], fontsize=12,
            color="#F44336", fontweight="bold")
    ax.text(e2[0] - 0.4, e2[1] + 0.2, labels[1], fontsize=12,
            color="#2196F3", fontweight="bold")


def plot_transformation_side_by_side(matrix, grid_range=4, figsize=(12, 5),
                                     title=None):
    """Show original grid and transformed grid side by side."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize)
    M = np.asarray(matrix, dtype=float)

    # Original
    setup_2d_axes(ax1, grid_range, "Original")
    plot_grid_2d(ax1, matrix=None, grid_range=grid_range, color="#888888")
    plot_basis_vectors(ax1)

    # Transformed
    max_val = max(grid_range, np.abs(M).max() * grid_range)
    setup_2d_axes(ax2, max_val, "Transformed")
    plot_grid_2d(ax2, matrix=M, grid_range=grid_range, color="#2196F3")
    plot_basis_vectors(ax2, matrix=M, labels=("Ae1", "Ae2"))

    if title:
        fig.suptitle(title, fontsize=14, fontweight="bold")
    fig.tight_layout()
    return fig, (ax1, ax2)


def display_matrix(matrix, name="A", fmt=".2f"):
    """Display a matrix as formatted HTML in a notebook."""
    M = np.asarray(matrix)
    rows, cols = M.shape
    html = f'<div style="display:inline-block; margin:10px; text-align:center;">'
    html += f'<b>{name}</b> = '
    html += '<table style="display:inline-block; border-left:2px solid black; border-right:2px solid black; border-spacing:8px 4px;">'
    for i in range(rows):
        html += "<tr>"
        for j in range(cols):
            val = M[i, j]
            if val == int(val):
                html += f'<td style="text-align:right; padding:2px 8px;">{int(val)}</td>'
            else:
                html += f'<td style="text-align:right; padding:2px 8px;">{val:{fmt}}</td>'
        html += "</tr>"
    html += "</table></div>"
    display(HTML(html))


def display_augmented_matrix(matrix, divider_col, name="", fmt=".2f"):
    """Display an augmented matrix with a vertical divider line."""
    M = np.asarray(matrix)
    rows, cols = M.shape
    html = f'<div style="display:inline-block; margin:10px; text-align:center;">'
    if name:
        html += f'<b>{name}</b> = '
    html += '<table style="display:inline-block; border-left:2px solid black; border-right:2px solid black; border-spacing:0px 4px;">'
    for i in range(rows):
        html += "<tr>"
        for j in range(cols):
            border = "border-left:2px solid black; " if j == divider_col else ""
            val = M[i, j]
            if val == int(val):
                html += f'<td style="text-align:right; padding:2px 8px; {border}">{int(val)}</td>'
            else:
                html += f'<td style="text-align:right; padding:2px 8px; {border}">{val:{fmt}}</td>'
        html += "</tr>"
    html += "</table></div>"
    display(HTML(html))


def plot_parallelogram(v1, v2, ax=None, grid_range=5, figsize=(6, 6)):
    """Plot the parallelogram formed by two vectors (determinant visualization)."""
    fig, ax = setup_2d_axes(ax, grid_range, figsize=figsize)
    v1, v2 = np.asarray(v1, dtype=float), np.asarray(v2, dtype=float)

    # Parallelogram
    vertices = np.array([[0, 0], v1, v1 + v2, v2, [0, 0]])
    polygon = plt.Polygon(vertices[:4], alpha=0.2, color="#2196F3")
    ax.add_patch(polygon)

    # Vectors
    plot_vectors_2d([v1, v2], labels=["v1", "v2"],
                    colors=["#F44336", "#2196F3"], ax=ax, grid_range=grid_range)

    det = v1[0] * v2[1] - v1[1] * v2[0]
    ax.set_title(f"Area = |det| = |{det:.2f}| = {abs(det):.2f}", fontsize=13)
    return fig, ax


def plot_eigenspaces_2d(matrix, ax=None, grid_range=5, figsize=(6, 6)):
    """Plot eigenspaces of a 2x2 matrix as lines through the origin."""
    M = np.asarray(matrix, dtype=float)
    eigenvalues, eigenvectors = np.linalg.eig(M)

    fig, ax = setup_2d_axes(ax, grid_range, figsize=figsize)
    colors = ["#F44336", "#4CAF50"]
    t = np.linspace(-grid_range, grid_range, 100)

    for i, (val, vec) in enumerate(zip(eigenvalues, eigenvectors.T)):
        if np.isreal(val):
            val = val.real
            vec = vec.real
            line = np.outer(t, vec)
            ax.plot(line[:, 0], line[:, 1], color=colors[i], linewidth=2,
                    label=f"$\\lambda_{i+1}={val:.2f}$", alpha=0.7)
            # Draw the eigenvector
            ax.annotate(
                "", xy=vec, xytext=[0, 0],
                arrowprops=dict(arrowstyle="->,head_width=0.3,head_length=0.2",
                                color=colors[i], lw=2.5))

    ax.legend(fontsize=11)
    ax.set_title("Eigenspaces", fontsize=13)
    return fig, ax

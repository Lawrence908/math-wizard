"""Matrix transformation visualization engine."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from IPython.display import display, HTML

from . import plotting


def apply_to_grid(matrix, grid_range=4, n_points=50):
    """
    Generate before/after grid points for a 2x2 transformation.

    Returns (original_points, transformed_points) each shape (2, n_points^2).
    """
    M = np.asarray(matrix, dtype=float)
    t = np.linspace(-grid_range, grid_range, n_points)
    xx, yy = np.meshgrid(t, t)
    original = np.array([xx.ravel(), yy.ravel()])
    transformed = M @ original
    return original, transformed


def get_shape(name="square"):
    """
    Get named shape as (2, N) array of points forming a closed polygon.

    Available: 'square', 'F', 'triangle', 'circle', 'house'.
    """
    if name == "square":
        pts = np.array([[0, 1, 1, 0, 0],
                         [0, 0, 1, 1, 0]], dtype=float)
    elif name == "F":
        pts = np.array([
            [0, 0, 0.2, 0.2, 0.6, 0.6, 0.2, 0.2, 0.8, 0.8, 0, 0],
            [0, 1, 1, 0.8, 0.8, 0.6, 0.6, 0.4, 0.4, 0.2, 0.2, 0],
        ], dtype=float)
        # Center the F
        pts[0] -= 0.4
        pts[1] -= 0.5
    elif name == "triangle":
        pts = np.array([[0, 1, 0.5, 0],
                         [0, 0, 1, 0]], dtype=float)
        pts[0] -= 0.5
        pts[1] -= 1 / 3
    elif name == "circle":
        theta = np.linspace(0, 2 * np.pi, 40)
        pts = np.array([np.cos(theta), np.sin(theta)])
    elif name == "house":
        pts = np.array([
            [0, 1, 1, 0.5, 0, 0],
            [0, 0, 0.6, 1, 0.6, 0],
        ], dtype=float)
        pts[0] -= 0.5
        pts[1] -= 0.4
    else:
        raise ValueError(f"Unknown shape: {name}")
    return pts


def apply_to_shape(matrix, shape_points):
    """Transform a shape by a matrix. Returns transformed (2, N) array."""
    M = np.asarray(matrix, dtype=float)
    return M @ np.asarray(shape_points, dtype=float)


def interpolate_matrix(matrix, t):
    """Interpolate between identity and matrix at parameter t in [0, 1]."""
    M = np.asarray(matrix, dtype=float)
    I = np.eye(M.shape[0])
    return (1 - t) * I + t * M


def plot_shape_transformation(matrix, shape_name="F", grid_range=3,
                               figsize=(12, 5)):
    """Show a shape before and after transformation, side by side."""
    M = np.asarray(matrix, dtype=float)
    shape = get_shape(shape_name)
    transformed = apply_to_shape(M, shape)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize)

    plotting.setup_2d_axes(ax1, grid_range, "Original")
    ax1.fill(shape[0], shape[1], alpha=0.3, color="#2196F3")
    ax1.plot(shape[0], shape[1], color="#2196F3", linewidth=2)
    plotting.plot_basis_vectors(ax1)

    max_val = max(grid_range, np.abs(transformed).max() + 1)
    plotting.setup_2d_axes(ax2, max_val, "Transformed")
    ax2.fill(transformed[0], transformed[1], alpha=0.3, color="#F44336")
    ax2.plot(transformed[0], transformed[1], color="#F44336", linewidth=2)
    plotting.plot_basis_vectors(ax2, matrix=M, labels=("Ae1", "Ae2"))

    fig.tight_layout()
    return fig, (ax1, ax2)


def animate_transformation(matrix, fig=None, ax=None, grid_range=4,
                           frames=40, interval=50, figsize=(6, 6)):
    """
    Animate the smooth interpolation from identity to the given matrix.

    Returns the matplotlib FuncAnimation object. In Jupyter with %matplotlib widget,
    this will display as an interactive animation.
    """
    M = np.asarray(matrix, dtype=float)

    if fig is None or ax is None:
        fig, ax = plt.subplots(1, 1, figsize=figsize)

    t_vals = np.linspace(-grid_range, grid_range, 200)
    lines_at = np.linspace(-grid_range, grid_range, 9)

    # Pre-compute grid lines for the identity
    v_lines_orig = []
    h_lines_orig = []
    for val in lines_at:
        v_lines_orig.append(np.array([np.full_like(t_vals, val), t_vals]))
        h_lines_orig.append(np.array([t_vals, np.full_like(t_vals, val)]))

    # Basis vectors
    e1_orig = np.array([1.0, 0.0])
    e2_orig = np.array([0.0, 1.0])

    def init():
        ax.clear()
        return []

    def update(frame):
        ax.clear()
        t = frame / (frames - 1)
        Mt = interpolate_matrix(M, t)

        max_val = max(grid_range, np.abs(Mt).max() * grid_range * 0.8)
        plotting.setup_2d_axes(ax, max_val)
        ax.set_title(f"t = {t:.2f}", fontsize=13)

        # Draw transformed grid
        for pts in v_lines_orig:
            tp = Mt @ pts
            ax.plot(tp[0], tp[1], color="#2196F3", alpha=0.3, linewidth=0.8)
        for pts in h_lines_orig:
            tp = Mt @ pts
            ax.plot(tp[0], tp[1], color="#2196F3", alpha=0.3, linewidth=0.8)

        # Basis vectors
        e1t = Mt @ e1_orig
        e2t = Mt @ e2_orig
        ax.annotate("", xy=e1t, xytext=[0, 0],
                     arrowprops=dict(arrowstyle="->,head_width=0.3,head_length=0.2",
                                     color="#F44336", lw=2.5))
        ax.annotate("", xy=e2t, xytext=[0, 0],
                     arrowprops=dict(arrowstyle="->,head_width=0.3,head_length=0.2",
                                     color="#2196F3", lw=2.5))

        return []

    anim = FuncAnimation(fig, update, init_func=init, frames=frames,
                         interval=interval, blit=False)
    return anim


def named_transformations():
    """Return a dict of named 2x2 transformation matrices."""
    return {
        "Identity": np.eye(2),
        "Rotation 45deg": np.array([
            [np.cos(np.pi / 4), -np.sin(np.pi / 4)],
            [np.sin(np.pi / 4), np.cos(np.pi / 4)],
        ]),
        "Rotation 90deg": np.array([[0, -1], [1, 0]], dtype=float),
        "Reflection (x-axis)": np.array([[1, 0], [0, -1]], dtype=float),
        "Reflection (y-axis)": np.array([[-1, 0], [0, 1]], dtype=float),
        "Reflection (y=x)": np.array([[0, 1], [1, 0]], dtype=float),
        "Horizontal shear": np.array([[1, 1], [0, 1]], dtype=float),
        "Vertical shear": np.array([[1, 0], [1, 1]], dtype=float),
        "Scale 2x": np.array([[2, 0], [0, 2]], dtype=float),
        "Scale x2, y0.5": np.array([[2, 0], [0, 0.5]], dtype=float),
        "Projection onto x-axis": np.array([[1, 0], [0, 0]], dtype=float),
        "Projection onto y-axis": np.array([[0, 0], [0, 1]], dtype=float),
        "Squeeze": np.array([[2, 0], [0, 0.5]], dtype=float),
    }


def rotation_matrix(theta_degrees):
    """Create a 2x2 rotation matrix for the given angle in degrees."""
    theta = np.radians(theta_degrees)
    return np.array([
        [np.cos(theta), -np.sin(theta)],
        [np.sin(theta), np.cos(theta)],
    ])


def compose_and_plot(A, B, shape_name="F", grid_range=3, figsize=(16, 4)):
    """
    Visualize composition of two transformations: original -> B -> AB.
    Shows that order matters by also showing BA.
    """
    A, B = np.asarray(A, dtype=float), np.asarray(B, dtype=float)
    shape = get_shape(shape_name)

    fig, axes = plt.subplots(1, 4, figsize=figsize)

    def draw_shape(ax, pts, color, title):
        max_val = max(grid_range, np.abs(pts).max() + 1)
        plotting.setup_2d_axes(ax, max_val, title)
        ax.fill(pts[0], pts[1], alpha=0.3, color=color)
        ax.plot(pts[0], pts[1], color=color, linewidth=2)

    draw_shape(axes[0], shape, "#2196F3", "Original")
    draw_shape(axes[1], B @ shape, "#FF9800", "After B")
    draw_shape(axes[2], A @ B @ shape, "#F44336", "After AB")
    draw_shape(axes[3], B @ A @ shape, "#4CAF50", "After BA")

    fig.suptitle("Composition: AB vs BA", fontsize=14, fontweight="bold")
    fig.tight_layout()
    return fig, axes

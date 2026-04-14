"""Universal plotting helpers -- used by all subject areas."""

import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display, HTML

from .styles import KID_COLORS, ACADEMIC_COLORS


def setup_number_line(ax=None, start=0, end=10, step=1, figsize=(10, 2),
                      title="", show_ticks=True, show_labels=True):
    """
    Create a horizontal number line -- the foundation for elementary math visuals.

    Parameters
    ----------
    start, end : int
        Range of the number line.
    step : int
        Spacing between tick marks.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    padding = (end - start) * 0.05
    ax.set_xlim(start - padding, end + padding)
    ax.set_ylim(-1, 1)

    # Main line
    ax.axhline(y=0, color="#333", linewidth=2, zorder=1)

    # Arrows at ends
    ax.annotate("", xy=(end + padding * 0.7, 0), xytext=(end, 0),
                arrowprops=dict(arrowstyle="->", color="#333", lw=2))
    ax.annotate("", xy=(start - padding * 0.7, 0), xytext=(start, 0),
                arrowprops=dict(arrowstyle="->", color="#333", lw=2))

    # Ticks and labels
    if show_ticks:
        for val in range(start, end + 1, step):
            ax.plot([val, val], [-0.15, 0.15], color="#333", linewidth=2)
            if show_labels:
                ax.text(val, -0.45, str(val), ha="center", va="top",
                        fontsize=12, fontweight="bold")

    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)

    return fig, ax


def setup_2d_axes(ax=None, grid_range=5, title="", figsize=(6, 6)):
    """Create or configure 2D axes with origin-centered grid.

    Used by university-level notebooks (linear algebra, etc.).
    """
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


def setup_grid_paper(ax=None, xmax=10, ymax=10, figsize=(6, 6)):
    """Graph-paper-style grid for elementary math (addition, multiplication, etc.)."""
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    ax.set_xlim(-0.5, xmax + 0.5)
    ax.set_ylim(-0.5, ymax + 0.5)
    ax.set_aspect("equal")
    ax.set_xticks(range(xmax + 1))
    ax.set_yticks(range(ymax + 1))
    ax.grid(True, alpha=0.4, linestyle="-")
    for spine in ax.spines.values():
        spine.set_linewidth(1.5)

    return fig, ax


def highlight_region(ax, x_range, y_range, color="#FFD43B", alpha=0.4, label=None):
    """Shade a rectangular region on the given axes."""
    from matplotlib.patches import Rectangle
    x_min, x_max = x_range
    y_min, y_max = y_range
    rect = Rectangle((x_min, y_min), x_max - x_min, y_max - y_min,
                     facecolor=color, alpha=alpha, edgecolor=color, linewidth=2,
                     label=label)
    ax.add_patch(rect)


def display_big_number(number, color="#4DABF7", size=48, label=""):
    """Display a large, colorful number as HTML -- for elementary celebrations."""
    html = f'''
    <div style="text-align:center; padding:15px;">
        {"<div style='font-size:16px; color:#666;'>" + label + "</div>" if label else ""}
        <div style="font-size:{size}px; color:{color}; font-weight:bold; font-family:sans-serif;">
            {number}
        </div>
    </div>
    '''
    display(HTML(html))


def display_equation(equation_html, size=28, color="#333"):
    """Display an equation as big HTML -- more readable than LaTeX for young kids."""
    html = f'''
    <div style="text-align:center; padding:20px; font-size:{size}px;
                color:{color}; font-family:sans-serif; font-weight:bold;">
        {equation_html}
    </div>
    '''
    display(HTML(html))

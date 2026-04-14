"""
Generate animated GIF assets for the Math Wizard README.

Run from the repo root after ./setup.sh:

    python scripts/make_gifs.py

Output: assets/*.gif
"""

import sys
import os

# Use non-interactive backend before importing matplotlib
import matplotlib
matplotlib.use("Agg")

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation

# Ensure packages are importable when run without activating the venv
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for pkg_path in [
    REPO_ROOT,
    os.path.join(REPO_ROOT, "subjects", "university", "linear-algebra"),
    os.path.join(REPO_ROOT, "subjects", "university", "calculus2"),
]:
    if pkg_path not in sys.path:
        sys.path.insert(0, pkg_path)

ASSETS = os.path.join(REPO_ROOT, "assets")
os.makedirs(ASSETS, exist_ok=True)


# ---------------------------------------------------------------------------
# 1. Grid transformation: rotation 90 degrees
# ---------------------------------------------------------------------------

def make_grid_transform_gif(out_path, frames=50, fps=20):
    """Animate the coordinate grid deforming from I to a 90-degree rotation."""
    M = np.array([[0.0, -1.0], [1.0, 0.0]])  # 90-degree rotation
    grid_range = 3
    lines_at = np.linspace(-grid_range, grid_range, 9)
    t_vals = np.linspace(-grid_range, grid_range, 200)

    fig, ax = plt.subplots(figsize=(5, 5), facecolor="#0d1117")
    ax.set_facecolor("#0d1117")

    def interpolate(matrix, t):
        return (1 - t) * np.eye(2) + t * matrix

    def draw_frame(frame):
        ax.clear()
        ax.set_facecolor("#0d1117")
        t = frame / (frames - 1)
        Mt = interpolate(M, t)

        # Grid lines
        for val in lines_at:
            # Vertical lines in original
            pts = np.array([np.full_like(t_vals, val), t_vals])
            tp = Mt @ pts
            ax.plot(tp[0], tp[1], color="#2979ff", alpha=0.35, linewidth=0.9)
            # Horizontal lines
            pts = np.array([t_vals, np.full_like(t_vals, val)])
            tp = Mt @ pts
            ax.plot(tp[0], tp[1], color="#2979ff", alpha=0.35, linewidth=0.9)

        # Basis vectors
        e1t = Mt @ np.array([1.0, 0.0])
        e2t = Mt @ np.array([0.0, 1.0])
        ax.annotate("", xy=e1t, xytext=[0, 0],
                    arrowprops=dict(arrowstyle="->,head_width=0.25,head_length=0.18",
                                   color="#ff5252", lw=2.2))
        ax.annotate("", xy=e2t, xytext=[0, 0],
                    arrowprops=dict(arrowstyle="->,head_width=0.25,head_length=0.18",
                                   color="#69f0ae", lw=2.2))

        lim = grid_range + 0.5
        ax.set_xlim(-lim, lim)
        ax.set_ylim(-lim, lim)
        ax.set_aspect("equal")
        ax.axhline(0, color="#555", linewidth=0.6)
        ax.axvline(0, color="#555", linewidth=0.6)
        ax.tick_params(colors="#888")
        for spine in ax.spines.values():
            spine.set_color("#333")
        title_text = "Rotation 90°" if t > 0.95 else f"t = {t:.2f}"
        ax.set_title(title_text, color="#ccc", fontsize=12, pad=6)

    anim = FuncAnimation(fig, draw_frame, frames=frames, interval=1000 // fps)
    anim.save(out_path, writer="pillow", fps=fps, dpi=100)
    plt.close(fig)
    print(f"Saved: {out_path}")


# ---------------------------------------------------------------------------
# 2. Grid transformation: horizontal shear
# ---------------------------------------------------------------------------

def make_shear_gif(out_path, frames=50, fps=20):
    """Animate identity to a horizontal shear [[1,1],[0,1]]."""
    M = np.array([[1.0, 1.0], [0.0, 1.0]])
    grid_range = 3
    lines_at = np.linspace(-grid_range, grid_range, 9)
    t_vals = np.linspace(-grid_range, grid_range, 200)

    fig, ax = plt.subplots(figsize=(5, 5), facecolor="#0d1117")
    ax.set_facecolor("#0d1117")

    def interpolate(matrix, t):
        return (1 - t) * np.eye(2) + t * matrix

    def draw_frame(frame):
        ax.clear()
        ax.set_facecolor("#0d1117")
        t = frame / (frames - 1)
        Mt = interpolate(M, t)

        for val in lines_at:
            pts = np.array([np.full_like(t_vals, val), t_vals])
            tp = Mt @ pts
            ax.plot(tp[0], tp[1], color="#2979ff", alpha=0.35, linewidth=0.9)
            pts = np.array([t_vals, np.full_like(t_vals, val)])
            tp = Mt @ pts
            ax.plot(tp[0], tp[1], color="#2979ff", alpha=0.35, linewidth=0.9)

        e1t = Mt @ np.array([1.0, 0.0])
        e2t = Mt @ np.array([0.0, 1.0])
        ax.annotate("", xy=e1t, xytext=[0, 0],
                    arrowprops=dict(arrowstyle="->,head_width=0.25,head_length=0.18",
                                   color="#ff5252", lw=2.2))
        ax.annotate("", xy=e2t, xytext=[0, 0],
                    arrowprops=dict(arrowstyle="->,head_width=0.25,head_length=0.18",
                                   color="#69f0ae", lw=2.2))

        lim = grid_range + 1.2
        ax.set_xlim(-lim, lim)
        ax.set_ylim(-grid_range - 0.5, grid_range + 0.5)
        ax.set_aspect("equal")
        ax.axhline(0, color="#555", linewidth=0.6)
        ax.axvline(0, color="#555", linewidth=0.6)
        ax.tick_params(colors="#888")
        for spine in ax.spines.values():
            spine.set_color("#333")
        title_text = "Horizontal shear" if t > 0.95 else f"t = {t:.2f}"
        ax.set_title(title_text, color="#ccc", fontsize=12, pad=6)

    anim = FuncAnimation(fig, draw_frame, frames=frames, interval=1000 // fps)
    anim.save(out_path, writer="pillow", fps=fps, dpi=100)
    plt.close(fig)
    print(f"Saved: {out_path}")


# ---------------------------------------------------------------------------
# 3. Taylor polynomial convergence for sin(x)
# ---------------------------------------------------------------------------

def make_taylor_gif(out_path, fps=4):
    """Show successive Taylor polynomial approximations to sin(x) building up."""
    from math import factorial

    x = np.linspace(-2 * np.pi, 2 * np.pi, 500)
    orders = [1, 3, 5, 7, 9, 11, 13]

    fig, ax = plt.subplots(figsize=(7, 4), facecolor="#0d1117")
    ax.set_facecolor("#0d1117")

    palette = ["#ff5252", "#ff9800", "#ffeb3b", "#69f0ae", "#40c4ff", "#e040fb", "#ff6d00"]

    def taylor_sin(x_arr, n):
        result = np.zeros_like(x_arr, dtype=float)
        for k in range(n + 1):
            power = 2 * k + 1
            result += ((-1) ** k) / factorial(power) * x_arr ** power
        return result

    plot_frames = []

    for i, order in enumerate(orders):
        fig2, ax2 = plt.subplots(figsize=(7, 4), facecolor="#0d1117")
        ax2.set_facecolor("#0d1117")

        # Previous approximations (faded)
        for j in range(i):
            y_prev = taylor_sin(x, orders[j])
            y_prev = np.clip(y_prev, -4, 4)
            ax2.plot(x, y_prev, color=palette[j], alpha=0.18, linewidth=1.0)

        # Current approximation
        y = taylor_sin(x, order)
        y = np.clip(y, -4, 4)
        ax2.plot(x, y, color=palette[i], linewidth=2.0,
                 label=f"Order {2*order+1}")

        # True function
        ax2.plot(x, np.sin(x), color="white", linewidth=1.2, linestyle="--",
                 alpha=0.6, label="sin(x)")

        ax2.set_xlim(-2 * np.pi, 2 * np.pi)
        ax2.set_ylim(-2.2, 2.2)
        ax2.set_title(f"Taylor polynomial, order {2*order+1}",
                      color="#ccc", fontsize=12)
        ax2.tick_params(colors="#888")
        for spine in ax2.spines.values():
            spine.set_color("#333")
        ax2.axhline(0, color="#444", linewidth=0.8)
        ax2.axvline(0, color="#444", linewidth=0.8)
        leg = ax2.legend(facecolor="#222", edgecolor="#555", labelcolor="white",
                         fontsize=9, loc="upper right")

        fig2.tight_layout()
        fname = os.path.join(ASSETS, f"_taylor_frame_{i:02d}.png")
        fig2.savefig(fname, dpi=100, facecolor="#0d1117")
        plt.close(fig2)
        plot_frames.append(fname)

    plt.close(fig)

    # Assemble GIF using pillow
    from PIL import Image
    imgs = [Image.open(f) for f in plot_frames]
    # Hold last frame longer
    hold = [imgs[-1]] * 6
    imgs[0].save(
        out_path,
        save_all=True,
        append_images=imgs[1:] + hold,
        loop=0,
        duration=int(1000 / fps),
    )
    for f in plot_frames:
        os.remove(f)
    print(f"Saved: {out_path}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("Generating GIF assets for Math Wizard README...")
    print()

    make_grid_transform_gif(os.path.join(ASSETS, "grid_transform_rotation.gif"))
    make_shear_gif(os.path.join(ASSETS, "grid_transform_shear.gif"))
    make_taylor_gif(os.path.join(ASSETS, "taylor_series.gif"))

    print()
    print("Done. Files written to assets/")
    print("Add to README with:")
    print("  ![Grid rotation](assets/grid_transform_rotation.gif)")
    print("  ![Shear](assets/grid_transform_shear.gif)")
    print("  ![Taylor series](assets/taylor_series.gif)")

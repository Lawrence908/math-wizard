"""Trigonometry utilities for secondary math: right triangles, unit circle, identities (Grades 9-12)."""

import math
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Arc, FancyArrowPatch

from mathcore.styles import KID_COLORS

# ---------------------------------------------------------------------------
# Trig ratio definitions
# ---------------------------------------------------------------------------

TRIG_RATIOS = {
    "sin": "opposite / hypotenuse",
    "cos": "adjacent / hypotenuse",
    "tan": "opposite / adjacent",
}

TRIG_MEMORY_AID = "SOH-CAH-TOA"

SPECIAL_ANGLES = {
    0:   {"sin": 0,           "cos": 1,           "tan": 0},
    30:  {"sin": "1/2",       "cos": "sqrt(3)/2", "tan": "1/sqrt(3)"},
    45:  {"sin": "1/sqrt(2)", "cos": "1/sqrt(2)", "tan": 1},
    60:  {"sin": "sqrt(3)/2", "cos": "1/2",       "tan": "sqrt(3)"},
    90:  {"sin": 1,           "cos": 0,            "tan": "undefined"},
}

# ---------------------------------------------------------------------------
# Right triangle calculations
# ---------------------------------------------------------------------------

def find_missing_side(known_side, known_angle_deg, find="opposite"):
    """
    Given one side and one acute angle, find the missing side using trig ratios.

    Parameters
    ----------
    known_side : float
        Length of the known side.
    known_angle_deg : float
        The acute angle (in degrees) adjacent to the operation.
    find : str
        One of 'opposite', 'adjacent', 'hypotenuse'.
        The side to solve for.

    Returns
    -------
    dict with keys 'value', 'ratio_used', 'equation'.
    """
    theta = math.radians(known_angle_deg)
    sin_t = math.sin(theta)
    cos_t = math.cos(theta)
    tan_t = math.tan(theta)

    # Determine which ratio to use based on what's known vs wanted
    # Convention: known_side is labelled by its role relative to known_angle_deg
    # find tells us which role to find
    # This simplified version: given hyp -> find opp or adj; given opp/adj -> find hyp
    if find == "opposite":
        value = known_side * sin_t
        return {"value": value,
                "ratio_used": "sin",
                "equation": f"sin({known_angle_deg}) = opposite / {known_side:.4g}  =>  opposite = {value:.4g}"}
    elif find == "adjacent":
        value = known_side * cos_t
        return {"value": value,
                "ratio_used": "cos",
                "equation": f"cos({known_angle_deg}) = adjacent / {known_side:.4g}  =>  adjacent = {value:.4g}"}
    elif find == "hypotenuse":
        # Assume known_side is the opposite
        value = known_side / sin_t
        return {"value": value,
                "ratio_used": "sin",
                "equation": f"sin({known_angle_deg}) = {known_side:.4g} / hypotenuse  =>  hypotenuse = {value:.4g}"}
    else:
        raise ValueError(f"Unknown side: {find}")


def find_angle(opposite=None, adjacent=None, hypotenuse=None):
    """
    Find an acute angle given two sides of a right triangle.

    Provide exactly two of the three keyword arguments. Returns degrees.
    """
    if opposite is not None and hypotenuse is not None:
        return math.degrees(math.asin(opposite / hypotenuse))
    elif adjacent is not None and hypotenuse is not None:
        return math.degrees(math.acos(adjacent / hypotenuse))
    elif opposite is not None and adjacent is not None:
        return math.degrees(math.atan(opposite / adjacent))
    else:
        raise ValueError("Provide exactly two sides.")


def pythagorean_third_side(a=None, b=None, c=None):
    """
    Given two sides of a right triangle, find the third.

    Pass a and b (legs) to find hypotenuse c, or pass one leg + c to find the other leg.
    Returns the missing side length.
    """
    if a is not None and b is not None:
        return math.sqrt(a**2 + b**2)
    elif a is not None and c is not None:
        return math.sqrt(c**2 - a**2)
    elif b is not None and c is not None:
        return math.sqrt(c**2 - b**2)
    else:
        raise ValueError("Provide exactly two sides.")


def trig_ratio_value(angle_deg, ratio="sin"):
    """Return the numeric value of sin/cos/tan for an angle in degrees."""
    theta = math.radians(angle_deg)
    if ratio == "sin":
        return math.sin(theta)
    elif ratio == "cos":
        return math.cos(theta)
    elif ratio == "tan":
        if abs(math.cos(theta)) < 1e-12:
            return None  # undefined
        return math.tan(theta)
    else:
        raise ValueError(f"Unknown ratio: {ratio}")


# ---------------------------------------------------------------------------
# Visualisations
# ---------------------------------------------------------------------------

def draw_right_triangle(opposite, adjacent, angle_deg=None,
                         label_sides=True, figsize=(7, 5)):
    """
    Draw a labelled right triangle with legs 'opposite' and 'adjacent'.

    Parameters
    ----------
    opposite : float
        Length of the side opposite the reference angle.
    adjacent : float
        Length of the side adjacent to the reference angle (base).
    angle_deg : float, optional
        If provided, shows the angle label.  Computed from atan if None.
    label_sides : bool
        Whether to annotate side lengths.

    Returns
    -------
    (fig, ax)
    """
    if angle_deg is None:
        angle_deg = math.degrees(math.atan2(opposite, adjacent))
    hypotenuse = math.sqrt(opposite**2 + adjacent**2)

    # Scale so the triangle fits nicely
    scale = 5 / max(adjacent, opposite, hypotenuse)
    adj_s = adjacent * scale
    opp_s = opposite * scale
    hyp_s = hypotenuse * scale

    fig, ax = plt.subplots(figsize=figsize)

    # Vertices: right angle at origin, base along x-axis
    verts = np.array([[0, 0], [adj_s, 0], [0, opp_s]])
    tri = plt.Polygon(verts, fill=True, facecolor="#eaf4ff",
                      edgecolor="#2c3e50", linewidth=2)
    ax.add_patch(tri)

    # Right angle marker
    sq_size = 0.2
    ax.plot([sq_size, sq_size, 0], [0, sq_size, sq_size],
            color="#2c3e50", linewidth=1.5)

    # Angle arc at bottom-right vertex
    arc = Arc((adj_s, 0), 0.9, 0.9, angle=0,
              theta1=180 - angle_deg, theta2=180,
              color=KID_COLORS["red"], linewidth=2)
    ax.add_patch(arc)
    ax.text(adj_s - 0.6, 0.35, f"{angle_deg:.1f}°",
            fontsize=11, color=KID_COLORS["red"], fontweight="bold")

    if label_sides:
        # Adjacent (bottom)
        ax.text(adj_s / 2, -0.35, f"adjacent = {adjacent:.4g}",
                ha="center", fontsize=10, color=KID_COLORS["green"])
        # Opposite (left)
        ax.text(-1.1, opp_s / 2, f"opposite\n= {opposite:.4g}",
                ha="center", fontsize=10, color=KID_COLORS["blue"])
        # Hypotenuse (diagonal)
        mid_x = adj_s / 2 + 0.2
        mid_y = opp_s / 2 + 0.2
        ax.text(mid_x, mid_y, f"hyp = {hypotenuse:.4g}",
                ha="center", fontsize=10, color="#8e44ad",
                rotation=math.degrees(math.atan2(opp_s, -adj_s)) + 180)

    ax.set_xlim(-1.5, adj_s + 1)
    ax.set_ylim(-0.8, opp_s + 0.8)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"Right Triangle  (SOH-CAH-TOA)", fontsize=13,
                 fontweight="bold", pad=10)
    fig.tight_layout()
    return fig, ax


def draw_sohcahtoa_card(figsize=(8, 3.5)):
    """
    Display a SOH-CAH-TOA reference card.

    Returns (fig, ax).
    """
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_xlim(0, 9)
    ax.set_ylim(0, 4)
    ax.axis("off")

    colors = [KID_COLORS["blue"], KID_COLORS["green"], KID_COLORS["red"]]
    labels = ["SOH", "CAH", "TOA"]
    formulas = [
        "sin θ = Opposite / Hypotenuse",
        "cos θ = Adjacent / Hypotenuse",
        "tan θ = Opposite / Adjacent",
    ]

    for i, (lbl, fml, col) in enumerate(zip(labels, formulas, colors)):
        x = 1.5 + i * 3
        ax.text(x, 3.2, lbl, fontsize=22, fontweight="bold",
                ha="center", color=col,
                bbox=dict(boxstyle="round,pad=0.4", facecolor="white",
                          edgecolor=col, linewidth=2))
        ax.text(x, 1.6, fml, fontsize=10, ha="center", color="#2c3e50")

    ax.set_title("SOH-CAH-TOA Reference Card", fontsize=14,
                 fontweight="bold", pad=8)
    fig.tight_layout()
    return fig, ax


def draw_special_angles_table(figsize=(9, 4)):
    """
    Render a table of exact trig values for special angles (0, 30, 45, 60, 90).

    Returns (fig, ax).
    """
    angles = [0, 30, 45, 60, 90]
    ratios = ["sin", "cos", "tan"]

    fig, ax = plt.subplots(figsize=figsize)
    ax.axis("off")

    header = ["Angle"] + ratios
    rows = []
    for ang in angles:
        row = [f"{ang}°"]
        for r in ratios:
            val = SPECIAL_ANGLES[ang][r]
            row.append(str(val))
        rows.append(row)

    tbl = ax.table(cellText=rows, colLabels=header,
                   loc="center", cellLoc="center")
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(12)
    tbl.scale(1.4, 2.0)

    # Style header row
    for col in range(len(header)):
        tbl[0, col].set_facecolor("#2c3e50")
        tbl[0, col].set_text_props(color="white", fontweight="bold")

    # Alternating row colours
    for row in range(1, len(rows) + 1):
        bg = "#eaf4ff" if row % 2 == 0 else "white"
        for col in range(len(header)):
            tbl[row, col].set_facecolor(bg)

    ax.set_title("Exact Values of Special Angles", fontsize=13,
                 fontweight="bold", pad=20)
    fig.tight_layout()
    return fig, ax


# ---------------------------------------------------------------------------
# Law of Sines and Law of Cosines (grade 11)
# ---------------------------------------------------------------------------

def law_of_cosines_side(b, c, A_deg):
    """
    Find side a using the Law of Cosines: a^2 = b^2 + c^2 - 2bc*cos(A).

    Parameters
    ----------
    b, c : float
        Known sides adjacent to angle A.
    A_deg : float
        Included angle in degrees.

    Returns
    -------
    float
        Side a.
    """
    A = math.radians(A_deg)
    a_sq = b ** 2 + c ** 2 - 2 * b * c * math.cos(A)
    if a_sq < 0:
        raise ValueError("Invalid triangle: a^2 is negative")
    return math.sqrt(a_sq)


def law_of_cosines_angle(a, b, c):
    """
    Find angle A using the Law of Cosines: cos(A) = (b^2 + c^2 - a^2) / (2bc).

    Returns angle A in degrees.
    """
    cos_A = (b ** 2 + c ** 2 - a ** 2) / (2 * b * c)
    cos_A = max(-1.0, min(1.0, cos_A))
    return math.degrees(math.acos(cos_A))


def law_of_sines_find_side(a, A_deg, B_deg):
    """
    Find side b using the Law of Sines given a, angle A, angle B.

    a / sin(A) = b / sin(B)
    """
    ratio = a / math.sin(math.radians(A_deg))
    return ratio * math.sin(math.radians(B_deg))


def law_of_sines_find_angle(a, A_deg, b):
    """
    Find angle B using the Law of Sines given a, angle A, side b.

    Returns angle B in degrees (acute solution).
    """
    sin_B = b * math.sin(math.radians(A_deg)) / a
    if abs(sin_B) > 1:
        raise ValueError(f"No solution: sin(B) = {sin_B:.4f} > 1")
    return math.degrees(math.asin(sin_B))


def law_of_sines_steps(a, A_deg, b=None, B_deg=None):
    """
    Return explanation strings for the Law of Sines.

    Provide a and A_deg (known pair) and either b (find B_deg) or B_deg (find b).
    """
    ratio = a / math.sin(math.radians(A_deg))
    steps = [
        f"Law of Sines: a / sin(A) = b / sin(B)",
        f"Known: a = {a}, A = {A_deg} deg",
        f"Ratio = {a} / sin({A_deg} deg) = {a} / {math.sin(math.radians(A_deg)):.4f} = {ratio:.4f}",
    ]
    if b is None and B_deg is not None:
        b_val = ratio * math.sin(math.radians(B_deg))
        steps += [
            f"Find side b with B = {B_deg} deg:",
            f"b = {ratio:.4f} x sin({B_deg} deg) = {ratio:.4f} x {math.sin(math.radians(B_deg)):.4f}",
            f"b = {b_val:.4f}",
        ]
    elif B_deg is None and b is not None:
        sin_B = b / ratio
        B_val = math.degrees(math.asin(sin_B))
        steps += [
            f"Find angle B with b = {b}:",
            f"sin(B) = b / ratio = {b} / {ratio:.4f} = {sin_B:.4f}",
            f"B = arcsin({sin_B:.4f}) = {B_val:.2f} deg",
        ]
    return steps


def law_of_cosines_steps(b, c, A_deg):
    """Return explanation strings for the Law of Cosines finding side a."""
    A = math.radians(A_deg)
    a_sq = b ** 2 + c ** 2 - 2 * b * c * math.cos(A)
    a = math.sqrt(max(0, a_sq))
    steps = [
        f"Law of Cosines: a^2 = b^2 + c^2 - 2bc * cos(A)",
        f"Known: b = {b}, c = {c}, A = {A_deg} deg",
        f"a^2 = {b}^2 + {c}^2 - 2 x {b} x {c} x cos({A_deg} deg)",
        f"a^2 = {b*b} + {c*c} - {2*b*c:.4g} x {math.cos(A):.4f}",
        f"a^2 = {b*b} + {c*c} - {2*b*c*math.cos(A):.4g}",
        f"a^2 = {a_sq:.4g}",
        f"a = sqrt({a_sq:.4g}) = {a:.4f}",
    ]
    return steps


def draw_general_triangle(vertices, labels=None, ax=None, figsize=(8, 6),
                           color=None, title=""):
    """
    Draw a triangle given 3 vertex (x, y) pairs with optional side/angle labels.

    Parameters
    ----------
    vertices : list of (x, y) pairs
        Three vertices: [v0, v1, v2].
    labels : dict, optional
        Keys: "a", "b", "c" for side labels; "A", "B", "C" for angle labels.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if color is None:
        color = KID_COLORS["blue"]

    v = [np.array(v) for v in vertices]
    xs = [v[0][0], v[1][0], v[2][0], v[0][0]]
    ys = [v[0][1], v[1][1], v[2][1], v[0][1]]

    ax.fill([v[0][0], v[1][0], v[2][0]], [v[0][1], v[1][1], v[2][1]],
            facecolor=color, alpha=0.15, edgecolor=color, linewidth=2.5)
    ax.plot(xs, ys, color=color, linewidth=2.5)

    if labels is not None:
        mids = [
            (v[0] + v[1]) / 2,  # side between v0 and v1 -> opposite to v2 -> "c"
            (v[1] + v[2]) / 2,  # side between v1 and v2 -> opposite to v0 -> "a"
            (v[0] + v[2]) / 2,  # side between v0 and v2 -> opposite to v1 -> "b"
        ]
        side_keys = ["c", "a", "b"]
        angle_verts = [v[2], v[0], v[1]]
        angle_keys = ["C", "A", "B"]

        all_x = [vi[0] for vi in v]
        all_y = [vi[1] for vi in v]
        pad = max(max(all_x) - min(all_x), max(all_y) - min(all_y)) * 0.07

        for mid, sk in zip(mids, side_keys):
            if sk in labels:
                ax.text(mid[0], mid[1] + pad * 0.5, labels[sk],
                        ha="center", fontsize=11, fontweight="bold",
                        color=KID_COLORS["green"])

        for vi, ak in zip(angle_verts, angle_keys):
            if ak in labels:
                ax.text(vi[0], vi[1] + pad * 0.7, labels[ak],
                        ha="center", fontsize=10, fontweight="bold",
                        color=KID_COLORS["orange"])

    all_x = [vi[0] for vi in v]
    all_y = [vi[1] for vi in v]
    pad = max(max(all_x) - min(all_x), max(all_y) - min(all_y)) * 0.25
    ax.set_xlim(min(all_x) - pad, max(all_x) + pad)
    ax.set_ylim(min(all_y) - pad, max(all_y) + pad)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=12)

    return fig, ax


def draw_triangle_sas(b, c, A_deg, ax=None, figsize=(8, 6), color=None, title=""):
    """
    Draw a triangle given two sides and the included angle (SAS).

    Side b is along the x-axis, side c is at angle A from the origin.
    Computes and labels all sides and angles.
    """
    a = law_of_cosines_side(b, c, A_deg)
    B_deg = law_of_cosines_angle(b, a, c)
    C_deg = 180 - A_deg - B_deg

    v0 = np.array([0.0, 0.0])
    v1 = np.array([b, 0.0])
    A_rad = math.radians(A_deg)
    v2 = np.array([c * math.cos(A_rad), c * math.sin(A_rad)])

    labels = {
        "a": f"a = {a:.3g}",
        "b": f"b = {b}",
        "c": f"c = {c}",
        "A": f"A = {A_deg:.1f}",
        "B": f"B = {B_deg:.1f}",
        "C": f"C = {C_deg:.1f}",
    }
    return draw_general_triangle([v0, v1, v2], labels=labels, ax=ax,
                                  figsize=figsize, color=color,
                                  title=title or f"SAS: b={b}, c={c}, A={A_deg} deg")


def draw_unit_circle(highlight_deg=None, figsize=(7, 7)):
    """
    Draw a unit circle with labelled quadrants and optional highlighted angle.

    Parameters
    ----------
    highlight_deg : float, optional
        If provided, draws the radius at this angle and annotates (cos, sin).

    Returns
    -------
    (fig, ax)
    """
    fig, ax = plt.subplots(figsize=figsize)
    theta = np.linspace(0, 2 * math.pi, 500)
    ax.plot(np.cos(theta), np.sin(theta), color="#2c3e50", linewidth=2)

    # Axes
    ax.axhline(0, color="#888", linewidth=1)
    ax.axvline(0, color="#888", linewidth=1)

    # Quadrant labels
    for qx, qy, ql in [(0.5, 0.5, "I"), (-0.5, 0.5, "II"),
                        (-0.5, -0.5, "III"), (0.5, -0.5, "IV")]:
        ax.text(qx, qy, ql, fontsize=14, ha="center", color="#aaa",
                fontweight="bold")

    # Key angle markers
    for deg in [0, 90, 180, 270]:
        rad = math.radians(deg)
        cx, cy = math.cos(rad), math.sin(rad)
        ax.plot(cx, cy, "o", color="#2c3e50", markersize=6)
        offset = 0.12
        ax.text(cx * (1 + offset), cy * (1 + offset), f"{deg}°",
                ha="center", va="center", fontsize=9, color="#555")

    if highlight_deg is not None:
        rad = math.radians(highlight_deg)
        cx, cy = math.cos(rad), math.sin(rad)
        ax.plot([0, cx], [0, cy], color=KID_COLORS["red"], linewidth=2.5)
        ax.plot(cx, cy, "o", color=KID_COLORS["red"], markersize=9, zorder=5)
        # Drop lines
        ax.plot([cx, cx], [0, cy], color=KID_COLORS["blue"],
                linewidth=1.5, linestyle="--")
        ax.plot([0, cx], [cy, cy], color=KID_COLORS["green"],
                linewidth=1.5, linestyle="--")
        ax.annotate(
            f"{highlight_deg}°\n(cos={cx:.3f}, sin={cy:.3f})",
            xy=(cx, cy), xytext=(cx + 0.25, cy + 0.15),
            fontsize=9, color=KID_COLORS["red"],
            arrowprops=dict(arrowstyle="->", color=KID_COLORS["red"]),
        )

    ax.set_aspect("equal")
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.5, 1.5)
    ax.set_title("Unit Circle", fontsize=14, fontweight="bold", pad=10)
    ax.grid(True, alpha=0.2)
    fig.tight_layout()
    return fig, ax


# ---------------------------------------------------------------------------
# Grade 12: trig function graphs, identities
# ---------------------------------------------------------------------------

def plot_trig_function(f_name="sin", a=1.0, b=1.0, h=0.0, k=0.0,
                       x_range=None, ax=None, figsize=(12, 5)):
    """
    Plot y = a * f(b*(x - h)) + k for f in sin, cos, tan.

    Parameters
    ----------
    f_name : str
        One of 'sin', 'cos', 'tan'.
    a, b, h, k : float
        Amplitude/stretch, frequency, phase shift, vertical shift.

    Returns
    -------
    (fig, ax)
    """
    if x_range is None:
        x_range = (-2 * np.pi, 2 * np.pi)

    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    xs = np.linspace(x_range[0], x_range[1], 1200)

    if f_name == "sin":
        parent_ys = np.sin(xs)
        transformed_ys = a * np.sin(b * (xs - h)) + k
    elif f_name == "cos":
        parent_ys = np.cos(xs)
        transformed_ys = a * np.cos(b * (xs - h)) + k
    elif f_name == "tan":
        parent_ys = np.tan(xs)
        parent_ys = np.where(np.abs(parent_ys) > 8, np.nan, parent_ys)
        transformed_ys = a * np.tan(b * (xs - h)) + k
        transformed_ys = np.where(np.abs(transformed_ys) > 8, np.nan, transformed_ys)
    else:
        raise ValueError(f"Unknown function: {f_name}")

    ax.plot(xs, parent_ys, color="#bbbbbb", linewidth=1.5, linestyle="--",
            label=f"y = {f_name}(x)  (parent)")
    ax.plot(xs, transformed_ys, color=KID_COLORS["blue"], linewidth=2.5,
            label=f"y = {a}·{f_name}({b}(x - {h})) + {k}")

    ax.axhline(0, color="#444", linewidth=0.8)
    ax.axvline(0, color="#444", linewidth=0.8)
    ax.grid(True, alpha=0.3)
    ax.set_xlabel("x (radians)", fontsize=12)
    ax.set_ylabel("y", fontsize=12)

    # x-ticks at multiples of pi/2
    ticks = np.arange(np.ceil(x_range[0] / (np.pi / 2)),
                      np.floor(x_range[1] / (np.pi / 2)) + 1) * (np.pi / 2)
    tick_labels = []
    for t in ticks:
        n = int(round(2 * t / np.pi))
        if n == 0:
            tick_labels.append("0")
        elif n == 2:
            tick_labels.append("pi")
        elif n == -2:
            tick_labels.append("-pi")
        elif n % 2 == 0:
            tick_labels.append(f"{n // 2}pi")
        elif n == 1:
            tick_labels.append("pi/2")
        elif n == -1:
            tick_labels.append("-pi/2")
        else:
            tick_labels.append(f"{n}pi/2")
    ax.set_xticks(ticks)
    ax.set_xticklabels(tick_labels, fontsize=9)

    if f_name in ("sin", "cos"):
        period = 2 * np.pi / abs(b) if b != 0 else float("inf")
        amplitude = abs(a)
        ax.set_title(
            f"y = {a}·{f_name}({b}(x-{h}))+{k}   |   Amplitude: {amplitude:.3g}, Period: {period:.3g}",
            fontsize=11, fontweight="bold")
        ax.set_ylim(min(-abs(a) - abs(k) - 1, -4),
                    max(abs(a) + abs(k) + 1, 4))
    else:
        period = np.pi / abs(b) if b != 0 else float("inf")
        ax.set_title(f"y = {a}·tan({b}(x-{h}))+{k}   |   Period: {period:.3g}",
                     fontsize=11, fontweight="bold")
        ax.set_ylim(-8, 8)

    ax.legend(fontsize=10, loc="upper right")
    return fig, ax


def list_trig_identities():
    """Return a dict of named trig identities."""
    return {
        "Pythagorean": "sin^2(theta) + cos^2(theta) = 1",
        "Quotient (tan)": "tan(theta) = sin(theta) / cos(theta)",
        "Quotient (cot)": "cot(theta) = cos(theta) / sin(theta)",
        "Double Angle (sin)": "sin(2theta) = 2 sin(theta) cos(theta)",
        "Double Angle (cos)": "cos(2theta) = cos^2(theta) - sin^2(theta)",
        "Sum (sin)": "sin(A+B) = sin(A)cos(B) + cos(A)sin(B)",
        "Sum (cos)": "cos(A+B) = cos(A)cos(B) - sin(A)sin(B)",
        "Pythagorean (tan)": "1 + tan^2(theta) = sec^2(theta)",
    }


def verify_identity_numerically(lhs_fn, rhs_fn, n_points=300):
    """
    Verify a trig identity numerically by comparing lhs_fn and rhs_fn at many angles.

    Parameters
    ----------
    lhs_fn, rhs_fn : callable
        Functions of a 1-D numpy array of angles in radians.
    n_points : int
        Number of test points in [0, 2*pi].

    Returns
    -------
    (max_error, is_identity) : (float, bool)
    """
    thetas = np.linspace(0.1, 2 * np.pi - 0.1, n_points)
    lhs = lhs_fn(thetas)
    rhs = rhs_fn(thetas)
    diff = np.abs(lhs - rhs)
    max_err = np.nanmax(diff)
    return float(max_err), bool(max_err < 1e-9)


def plot_identity_verification(lhs_fn, rhs_fn, lhs_label="LHS", rhs_label="RHS",
                                title="", figsize=(12, 5)):
    """
    Plot both sides of a trig identity over [0, 2*pi] to verify visually.

    Returns (fig, ax).
    """
    fig, ax = plt.subplots(figsize=figsize)
    thetas = np.linspace(0.05, 2 * np.pi - 0.05, 500)

    lhs_vals = lhs_fn(thetas)
    rhs_vals = rhs_fn(thetas)

    max_err, is_identity = verify_identity_numerically(lhs_fn, rhs_fn)

    ax.plot(thetas, lhs_vals, color=KID_COLORS["blue"], linewidth=2.5,
            label=lhs_label)
    ax.plot(thetas, rhs_vals, color=KID_COLORS["red"], linewidth=1.5,
            linestyle="--", label=rhs_label)

    ax.set_xlabel("theta (radians)", fontsize=12)
    ax.set_ylabel("Value", fontsize=12)
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=11)

    status = "Identity verified (max error < 1e-9)" if is_identity else f"NOT an identity (max error = {max_err:.3g})"
    full_title = f"{title}  |  {status}" if title else status
    ax.set_title(full_title, fontsize=11, fontweight="bold")
    return fig, ax


def degrees_to_radians(deg):
    """Convert degrees to radians."""
    return deg * np.pi / 180


def radians_to_degrees(rad):
    """Convert radians to degrees."""
    return rad * 180 / np.pi


def exact_trig_values():
    """Return a formatted string table of exact trig values for special angles."""
    rows = [
        ("0",   "0",          "1",          "0"),
        ("30",  "1/2",        "sqrt(3)/2",  "1/sqrt(3)"),
        ("45",  "1/sqrt(2)",  "1/sqrt(2)",  "1"),
        ("60",  "sqrt(3)/2",  "1/2",        "sqrt(3)"),
        ("90",  "1",          "0",          "undefined"),
    ]
    header = f"{'Angle':>8}  {'sin':>14}  {'cos':>14}  {'tan':>14}"
    divider = "-" * len(header)
    lines = [header, divider]
    for deg, s, c, t in rows:
        lines.append(f"{deg + chr(176):>8}  {s:>14}  {c:>14}  {t:>14}")
    return "\n".join(lines)

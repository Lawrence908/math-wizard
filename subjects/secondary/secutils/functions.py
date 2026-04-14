"""Function utilities for secondary math: linear, quadratic, systems of equations."""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import sympy as sp

from mathcore.styles import KID_COLORS

# ---------------------------------------------------------------------------
# Linear function representations
# ---------------------------------------------------------------------------

def slope_between(x1, y1, x2, y2):
    """
    Compute slope between two points.

    Returns float slope, or None if the line is vertical.
    """
    if x2 == x1:
        return None
    return (y2 - y1) / (x2 - x1)


def slope_intercept_form(m, b):
    """
    Return a clean string for y = mx + b.

    slope_intercept_form(2, -3) -> 'y = 2x - 3'
    slope_intercept_form(1, 0)  -> 'y = x'
    """
    if m == 0:
        return f"y = {b}"
    if m == 1:
        m_str = ""
    elif m == -1:
        m_str = "-"
    else:
        m_str = str(m)
    if b == 0:
        return f"y = {m_str}x"
    sign = "+" if b > 0 else "-"
    return f"y = {m_str}x {sign} {abs(b)}"


def standard_to_slope_intercept(A, B, C):
    """
    Convert Ax + By = C to slope-intercept form.

    Returns (m, b) as exact fractions via SymPy, and a string.
    """
    if B == 0:
        raise ValueError("B cannot be 0 for slope-intercept form (vertical line)")
    m = sp.Rational(-A, B)
    b = sp.Rational(C, B)
    m_val = float(m)
    b_val = float(b)
    return m_val, b_val, slope_intercept_form(m, b)


def point_slope_to_slope_intercept(m, x1, y1):
    """
    Convert point-slope form y - y1 = m(x - x1) to slope-intercept.

    Returns (m, b, string).
    """
    b = y1 - m * x1
    return m, b, slope_intercept_form(m, b)


def find_x_intercept(m, b):
    """Return x-intercept of y = mx + b, or None if horizontal (m=0, b!=0 -> no x-int)."""
    if m == 0:
        return None if b != 0 else "all x"
    return -b / m


def rate_of_change_table(m, b, x_values):
    """
    Build a table of (x, y) values and the constant rate of change.

    Returns list of (x, y) tuples.
    """
    return [(x, m * x + b) for x in x_values]


# ---------------------------------------------------------------------------
# System of linear equations
# ---------------------------------------------------------------------------

def solve_system_2x2(a1, b1, c1, a2, b2, c2):
    """
    Solve a1*x + b1*y = c1 and a2*x + b2*y = c2.

    Returns (x, y, type) where type is 'unique', 'no solution', or 'infinite'.
    Uses SymPy for exact arithmetic.
    """
    x, y = sp.symbols("x y")
    sol = sp.solve([a1*x + b1*y - c1, a2*x + b2*y - c2], [x, y])
    if not sol:
        return None, None, "no solution"
    if isinstance(sol, dict):
        xv = float(sol[x])
        yv = float(sol[y])
        return xv, yv, "unique"
    return None, None, "infinite"


def elimination_steps(a1, b1, c1, a2, b2, c2):
    """
    Show elimination steps to solve a1*x + b1*y = c1, a2*x + b2*y = c2.

    Returns a list of step strings.
    """
    steps = [
        f"Equation 1:  {a1}x + {b1}y = {c1}",
        f"Equation 2:  {a2}x + {b2}y = {c2}",
    ]
    # Find LCM of x-coefficients and multiply
    import math
    lcm_a = abs(a1 * a2) // math.gcd(abs(a1), abs(a2)) if a1 and a2 else 0
    if lcm_a:
        m1 = lcm_a // abs(a1)
        m2 = lcm_a // abs(a2)
        # Arrange so we subtract to eliminate x
        new_a1 = a1 * m1
        new_b1 = b1 * m1
        new_c1 = c1 * m1
        new_a2 = a2 * m2
        new_b2 = b2 * m2
        new_c2 = c2 * m2
        steps.append(f"Multiply Eq1 by {m1}:  {new_a1}x + {new_b1}y = {new_c1}")
        steps.append(f"Multiply Eq2 by {m2}:  {new_a2}x + {new_b2}y = {new_c2}")
        # Subtract eq2 from eq1
        diff_b = new_b1 - new_b2
        diff_c = new_c1 - new_c2
        steps.append(f"Subtract:  {diff_b}y = {diff_c}")
        if diff_b != 0:
            y_val = sp.Rational(diff_c, diff_b)
            steps.append(f"y = {y_val}")
            if a1 != 0:
                x_val = sp.Rational(c1 - b1 * y_val, a1)
                steps.append(f"Substitute y = {y_val} into Eq1:  x = {x_val}")
                steps.append(f"Solution: x = {x_val}, y = {y_val}")
    return steps


# ---------------------------------------------------------------------------
# Plotting
# ---------------------------------------------------------------------------

def plot_linear(m, b, x_range=(-10, 10), ax=None, label=None, color=None,
                figsize=(7, 6)):
    """
    Plot y = mx + b on a Cartesian plane.

    Returns (fig, ax).
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
        _style_cartesian(ax)
    else:
        fig = ax.figure

    xs = np.linspace(x_range[0], x_range[1], 300)
    ys = m * xs + b
    lbl = label or slope_intercept_form(m, b)
    ax.plot(xs, ys, color=color or KID_COLORS["blue"], linewidth=2, label=lbl)
    ax.legend(fontsize=11)
    return fig, ax


def plot_system(a1, b1, c1, a2, b2, c2, x_range=(-10, 10), figsize=(7, 6)):
    """
    Plot two lines (Ax + By = C form) and mark their intersection.

    Returns (fig, ax, solution_type).
    """
    fig, ax = plt.subplots(figsize=figsize)
    _style_cartesian(ax)

    xs = np.linspace(x_range[0], x_range[1], 400)
    colors = [KID_COLORS["blue"], KID_COLORS["red"]]

    for (A, B, C), col, num in zip([(a1, b1, c1), (a2, b2, c2)], colors, [1, 2]):
        if B != 0:
            ys = (C - A * xs) / B
            ax.plot(xs, ys, color=col, linewidth=2,
                    label=f"Eq {num}: {A}x + {B}y = {C}")
        else:
            x_vert = C / A
            ax.axvline(x_vert, color=col, linewidth=2,
                       label=f"Eq {num}: x = {x_vert}")

    xv, yv, sol_type = solve_system_2x2(a1, b1, c1, a2, b2, c2)
    if sol_type == "unique":
        ax.plot(xv, yv, "ko", markersize=9, zorder=5)
        ax.annotate(f"({xv:.2g}, {yv:.2g})", xy=(xv, yv),
                    xytext=(xv + 0.5, yv + 0.5), fontsize=11,
                    arrowprops=dict(arrowstyle="->", color="#333"), color="#333")

    ax.legend(fontsize=10)
    ax.set_title("System of Linear Equations", fontsize=13, fontweight="bold")
    return fig, ax, sol_type


def plot_function(expr_str, x_range=(-10, 10), ax=None, label=None,
                  color=None, figsize=(7, 6)):
    """
    Plot an arbitrary function given as a string (e.g. 'x**2 - 4*x + 3').

    Returns (fig, ax).
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
        _style_cartesian(ax)
    else:
        fig = ax.figure

    x = sp.Symbol("x")
    expr = sp.sympify(expr_str, locals={"x": x})
    f = sp.lambdify(x, expr, modules="numpy")
    xs = np.linspace(x_range[0], x_range[1], 600)
    ys = f(xs)

    ax.plot(xs, ys, color=color or KID_COLORS["blue"], linewidth=2,
            label=label or f"y = {expr_str}")
    ax.legend(fontsize=11)
    return fig, ax


# ---------------------------------------------------------------------------
# Slope visualisation
# ---------------------------------------------------------------------------

def draw_slope_triangle(m, b, x1, ax=None, figsize=(7, 6)):
    """
    Draw a slope triangle on the line y = mx + b starting at x1.

    The run goes from x1 to x1+1 and rise goes from y(x1) to y(x1+1).
    Returns (fig, ax).
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
        _style_cartesian(ax)
    else:
        fig = ax.figure

    x2 = x1 + 1
    y1_val = m * x1 + b
    y2_val = m * x2 + b

    # Triangle vertices
    ax.plot([x1, x2], [y1_val, y1_val], color=KID_COLORS["green"],
            linewidth=2.5, label=f"Run = 1")
    ax.plot([x2, x2], [y1_val, y2_val], color=KID_COLORS["red"],
            linewidth=2.5, label=f"Rise = {m:g}")
    ax.plot([x1, x2], [y1_val, y2_val], color=KID_COLORS["blue"],
            linewidth=2, label=f"y = {m:g}x + {b:g}")

    ax.plot([x1, x2], [y1_val, y2_val], "o", color=KID_COLORS["blue"],
            markersize=7, zorder=5)

    mid_x = (x1 + x2) / 2
    ax.text(mid_x, y1_val - 0.4, "run = 1", ha="center", fontsize=10,
            color=KID_COLORS["green"])
    ax.text(x2 + 0.15, (y1_val + y2_val) / 2, f"rise = {m:g}",
            ha="left", fontsize=10, color=KID_COLORS["red"])

    ax.legend(fontsize=10, loc="upper left")
    return fig, ax


# ---------------------------------------------------------------------------
# Internal helper
# ---------------------------------------------------------------------------

def _style_cartesian(ax):
    """Apply standard Cartesian axes style."""
    ax.axhline(0, color="#333", linewidth=1)
    ax.axvline(0, color="#333", linewidth=1)
    ax.grid(True, alpha=0.3)
    ax.xaxis.set_major_locator(ticker.MultipleLocator(2))
    ax.yaxis.set_major_locator(ticker.MultipleLocator(2))
    ax.set_xlabel("x", fontsize=12)
    ax.set_ylabel("y", fontsize=12)


# ---------------------------------------------------------------------------
# Quadratic functions (grade 11)
# ---------------------------------------------------------------------------

def standard_to_vertex(a, b, c):
    """
    Convert f(x) = ax^2 + bx + c to vertex form f(x) = a(x - h)^2 + k.

    Returns (a, h, k).
    """
    import math
    h = -b / (2 * a)
    k = c - b ** 2 / (4 * a)
    return a, h, k


def vertex_to_standard(a, h, k):
    """
    Convert f(x) = a(x - h)^2 + k to ax^2 + bx + c form.

    Returns (a, b, c).
    """
    b = -2 * a * h
    c = a * h ** 2 + k
    return a, b, c


def discriminant(a, b, c):
    """Return the discriminant D = b^2 - 4ac."""
    return b ** 2 - 4 * a * c


def discriminant_info(a, b, c):
    """
    Analyse the discriminant of ax^2 + bx + c = 0.

    Returns a dict with keys: D, num_roots, root_type, description.
    """
    D = discriminant(a, b, c)
    if D > 0:
        return {"D": D, "num_roots": 2, "root_type": "two real",
                "description": f"D = {D:.4g} > 0: two distinct real roots."}
    elif D == 0:
        return {"D": D, "num_roots": 1, "root_type": "one real (repeated)",
                "description": "D = 0: one repeated real root (parabola touches x-axis)."}
    else:
        return {"D": D, "num_roots": 0, "root_type": "no real (complex)",
                "description": f"D = {D:.4g} < 0: no real roots (parabola does not cross x-axis)."}


def quadratic_roots(a, b, c):
    """
    Solve ax^2 + bx + c = 0 using the quadratic formula.

    Returns (x1, x2). Raises ValueError if D < 0.
    """
    import math
    D = discriminant(a, b, c)
    if D < 0:
        raise ValueError(f"No real roots: discriminant = {D:.4g}")
    sqrt_D = math.sqrt(D)
    return (-b + sqrt_D) / (2 * a), (-b - sqrt_D) / (2 * a)


def quadratic_formula_steps(a, b, c):
    """
    Return explanation strings showing the quadratic formula applied to ax^2 + bx + c = 0.
    """
    import math
    D = discriminant(a, b, c)
    steps = [
        f"Equation: {a}x^2 + {b}x + {c} = 0",
        f"Quadratic formula: x = (-b +/- sqrt(b^2 - 4ac)) / (2a)",
        f"a = {a}, b = {b}, c = {c}",
        f"D = b^2 - 4ac = {b}^2 - 4({a})({c}) = {b*b} - {4*a*c} = {D}",
    ]
    if D < 0:
        steps.append(f"D = {D} < 0: no real solutions")
    elif D == 0:
        x = -b / (2 * a)
        steps += [f"D = 0: one repeated root", f"x = {-b} / {2*a} = {x:.4g}"]
    else:
        sqrt_D = math.sqrt(D)
        x1, x2 = (-b + sqrt_D) / (2 * a), (-b - sqrt_D) / (2 * a)
        steps += [
            f"sqrt(D) = sqrt({D}) = {sqrt_D:.4g}",
            f"x = ({-b} +/- {sqrt_D:.4g}) / {2*a}",
            f"x1 = ({-b} + {sqrt_D:.4g}) / {2*a} = {x1:.4g}",
            f"x2 = ({-b} - {sqrt_D:.4g}) / {2*a} = {x2:.4g}",
        ]
    return steps


def completing_the_square_steps(a, b, c):
    """
    Return explanation strings for completing the square on ax^2 + bx + c,
    converting to vertex form a(x - h)^2 + k.
    """
    _a, h, k = standard_to_vertex(a, b, c)
    half_b_over_a = b / (2 * a)
    square_term = half_b_over_a ** 2
    steps = [f"Start: {a}x^2 + {b}x + {c}"]
    if a != 1:
        steps.append(f"Factor out {a}: {a}(x^2 + {b/a}x) + {c}")
    steps += [
        f"Half the x-coefficient inside bracket: {half_b_over_a:.4g}",
        f"Square it: ({half_b_over_a:.4g})^2 = {square_term:.4g}",
        f"Add and subtract {square_term:.4g} inside the bracket",
        f"= {a}(x + {half_b_over_a:.4g})^2 - {a}*{square_term:.4g} + {c}",
        f"= {a}(x - ({h:.4g}))^2 + {k:.4g}",
        f"Vertex form: {a}(x - {h:.4g})^2 + {k:.4g}",
        f"Vertex: ({h:.4g}, {k:.4g})",
    ]
    return steps


def draw_parabola(a, b, c, ax=None, figsize=(8, 6), color=None,
                  x_range=None, title="", show_vertex=True,
                  show_axis=True, show_roots=True, show_y_int=True):
    """
    Plot f(x) = ax^2 + bx + c with annotations for vertex, axis of symmetry,
    x-intercepts, and y-intercept.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if color is None:
        color = KID_COLORS["blue"]

    _a, h, k = standard_to_vertex(a, b, c)

    if x_range is None:
        span = max(4, abs(h) + 4)
        x_range = (h - span, h + span)

    xs = np.linspace(x_range[0], x_range[1], 400)
    ys = a * xs ** 2 + b * xs + c

    ax.plot(xs, ys, color=color, linewidth=2.5,
            label=f"f(x) = {a}x^2 + {b}x + {c}")
    ax.axhline(0, color="#333", linewidth=1, alpha=0.5)
    ax.axvline(0, color="#333", linewidth=1, alpha=0.5)

    if show_vertex:
        ax.plot(h, k, "o", color=KID_COLORS["red"], markersize=12,
                markeredgecolor="#333", markeredgewidth=1.5, zorder=6,
                label=f"Vertex: ({h:.3g}, {k:.3g})")
        ax.annotate(f"V({h:.3g}, {k:.3g})",
                    xy=(h, k),
                    xytext=(h + 0.5, k + (abs(k) + 1) * 0.25),
                    fontsize=10, fontweight="bold", color=KID_COLORS["red"],
                    arrowprops=dict(arrowstyle="->", color=KID_COLORS["red"]))

    if show_axis:
        ax.axvline(h, color=KID_COLORS["purple"], linewidth=1.5,
                   linestyle="--", alpha=0.7, label=f"Axis: x = {h:.3g}")

    if show_roots:
        D = discriminant(a, b, c)
        if D >= 0:
            x1, x2 = quadratic_roots(a, b, c)
            if D == 0:
                ax.plot(x1, 0, "D", color=KID_COLORS["green"], markersize=10,
                        markeredgecolor="#333", zorder=6,
                        label=f"Root: ({x1:.3g}, 0)")
            else:
                ax.plot([x1, x2], [0, 0], "D", color=KID_COLORS["green"],
                        markersize=10, markeredgecolor="#333", zorder=6,
                        label=f"Roots: ({x1:.3g}, 0) and ({x2:.3g}, 0)")

    if show_y_int:
        ax.plot(0, c, "s", color=KID_COLORS["orange"], markersize=10,
                markeredgecolor="#333", zorder=6, label=f"y-int: (0, {c})")

    ax.set_xlabel("x", fontsize=12)
    ax.set_ylabel("f(x)", fontsize=12)
    ax.legend(fontsize=10, loc="best")
    _style_cartesian(ax)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=12)

    return fig, ax


def draw_discriminant_cases(figsize=(14, 5)):
    """
    Show three parabolas illustrating D > 0, D = 0, and D < 0 side by side.
    """
    fig, axes = plt.subplots(1, 3, figsize=figsize)
    cases = [
        (1, -3, 2, "D > 0: Two roots", KID_COLORS["green"]),
        (1, -2, 1, "D = 0: One root (repeated)", KID_COLORS["blue"]),
        (1, 0, 2, "D < 0: No real roots", KID_COLORS["red"]),
    ]
    for ax_i, (a_, b_, c_, label, col) in zip(axes, cases):
        draw_parabola(a_, b_, c_, ax=ax_i, color=col,
                      x_range=(-2, 5), title=label, show_axis=False)
    plt.tight_layout()
    return fig, axes


def draw_vertex_form(a, h, k, ax=None, figsize=(8, 6), color=None, title=""):
    """
    Plot f(x) = a(x - h)^2 + k and annotate vertex.

    Equivalent to draw_parabola but takes vertex form parameters.
    """
    _a, b, c = vertex_to_standard(a, h, k)
    return draw_parabola(_a, b, c, ax=ax, figsize=figsize, color=color,
                         title=title or f"f(x) = {a}(x - {h})^2 + {k}")


# ---------------------------------------------------------------------------
# Grade 12: function transformations, polynomial, rational, exponential, log
# ---------------------------------------------------------------------------

def _parent_function(f_type, xs):
    """Evaluate the parent function over xs. Returns ys array."""
    if f_type == "sin":
        return np.sin(xs)
    elif f_type == "cos":
        return np.cos(xs)
    elif f_type == "quadratic":
        return xs ** 2
    elif f_type == "sqrt":
        ys = np.where(xs >= 0, np.sqrt(np.maximum(xs, 0)), np.nan)
        return ys
    elif f_type == "abs":
        return np.abs(xs)
    else:
        raise ValueError(f"Unknown function type: {f_type}")


def plot_transformation(f_type="sin", a=1.0, b=1.0, h=0.0, k=0.0,
                        ax=None, figsize=(10, 5)):
    """
    Plot the parent function y = f(x) and the transformed y = a*f(b*(x-h)) + k.

    Parameters
    ----------
    f_type : str
        One of 'sin', 'cos', 'quadratic', 'sqrt', 'abs'.
    a, b, h, k : float
        Transformation parameters.

    Returns
    -------
    (fig, ax)
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    if f_type in ("sin", "cos"):
        xs = np.linspace(-3 * np.pi, 3 * np.pi, 800)
    else:
        xs = np.linspace(-6, 6, 600)

    parent_ys = _parent_function(f_type, xs)
    inner = b * (xs - h)
    transformed_ys = a * _parent_function(f_type, inner) + k

    ax.plot(xs, parent_ys, color="#aaaaaa", linewidth=1.5,
            linestyle="--", label=f"y = {f_type}(x)  (parent)")
    ax.plot(xs, transformed_ys, color=KID_COLORS["blue"], linewidth=2.5,
            label=f"y = {a}·{f_type}({b}(x - {h})) + {k}")

    ax.axhline(0, color="#333", linewidth=0.8)
    ax.axvline(0, color="#333", linewidth=0.8)
    ax.grid(True, alpha=0.3)
    ax.set_xlabel("x", fontsize=12)
    ax.set_ylabel("y", fontsize=12)
    ax.legend(fontsize=10, loc="upper right")
    ax.set_ylim(-6, 6)

    param_str = f"a={a}, b={b}, h={h}, k={k}"
    ax.set_title(f"Function Transformation: {param_str}", fontsize=12,
                 fontweight="bold")
    return fig, ax


def plot_polynomial(coeffs, x_range=(-5, 5), ax=None, figsize=(10, 5)):
    """
    Plot a polynomial with the given coefficients.

    Parameters
    ----------
    coeffs : list
        Coefficients [a_n, ..., a_1, a_0] as used by numpy.poly1d.
    x_range : tuple
        (x_min, x_max) for the plot domain.

    Returns
    -------
    (fig, ax)
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    p = np.poly1d(coeffs)
    xs = np.linspace(x_range[0], x_range[1], 600)
    ys = p(xs)

    ax.plot(xs, ys, color=KID_COLORS["blue"], linewidth=2.5, label=str(p))
    ax.axhline(0, color="#555", linewidth=0.8)
    ax.axvline(0, color="#555", linewidth=0.8)
    ax.grid(True, alpha=0.3)

    # Mark x-intercepts
    try:
        roots = np.roots(coeffs)
        real_roots = roots[np.isreal(roots)].real
        real_roots = real_roots[(real_roots >= x_range[0]) & (real_roots <= x_range[1])]
        if len(real_roots):
            ax.plot(real_roots, np.zeros_like(real_roots), "o",
                    color=KID_COLORS["red"], markersize=9, zorder=5,
                    label="x-intercepts")
    except Exception:
        pass

    # y-intercept
    y_int = p(0)
    ax.plot(0, y_int, "s", color=KID_COLORS["blue"], markersize=9, zorder=5,
            label=f"y-int: (0, {y_int:.3g})")

    degree = len(coeffs) - 1
    ax.set_title(f"Polynomial: degree {degree}", fontsize=12, fontweight="bold")
    ax.set_xlabel("x", fontsize=12)
    ax.set_ylabel("y", fontsize=12)
    ax.legend(fontsize=10)
    y_margin = max(abs(ys.min()), abs(ys.max())) * 0.1 + 1
    ax.set_ylim(ys.min() - y_margin, ys.max() + y_margin)
    return fig, ax


def plot_rational(numerator, denominator, x_range=(-8, 8), ax=None,
                  figsize=(10, 5)):
    """
    Plot a rational function numerator(x) / denominator(x).

    Parameters
    ----------
    numerator, denominator : list
        Coefficient lists for numpy.poly1d.

    Returns
    -------
    (fig, ax)
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    num_p = np.poly1d(numerator)
    den_p = np.poly1d(denominator)

    xs = np.linspace(x_range[0], x_range[1], 1200)
    with np.errstate(divide="ignore", invalid="ignore"):
        ys = num_p(xs) / den_p(xs)

    # Mask near-discontinuities
    ys = np.where(np.abs(ys) > 20, np.nan, ys)

    ax.plot(xs, ys, color=KID_COLORS["blue"], linewidth=2.5)
    ax.axhline(0, color="#555", linewidth=0.8)
    ax.axvline(0, color="#555", linewidth=0.8)
    ax.grid(True, alpha=0.3)
    ax.set_ylim(-15, 15)

    # Vertical asymptotes (roots of denominator not shared with numerator)
    den_roots = np.roots(denominator)
    num_roots = np.roots(numerator)
    for dr in den_roots:
        if np.isreal(dr):
            dr = dr.real
            is_hole = any(abs(dr - nr) < 1e-6 for nr in num_roots)
            if not is_hole and x_range[0] <= dr <= x_range[1]:
                ax.axvline(dr, color=KID_COLORS["red"], linewidth=1.5,
                           linestyle="--", alpha=0.8,
                           label=f"VA: x = {dr:.3g}")

    # Horizontal asymptote
    deg_n = len(numerator) - 1
    deg_d = len(denominator) - 1
    if deg_n < deg_d:
        ax.axhline(0, color=KID_COLORS["orange"], linewidth=1.5,
                   linestyle="--", alpha=0.8, label="HA: y = 0")
    elif deg_n == deg_d:
        ha_y = numerator[0] / denominator[0]
        ax.axhline(ha_y, color=KID_COLORS["orange"], linewidth=1.5,
                   linestyle="--", alpha=0.8, label=f"HA: y = {ha_y:.3g}")

    ax.set_xlabel("x", fontsize=12)
    ax.set_ylabel("y", fontsize=12)
    ax.set_title("Rational Function", fontsize=12, fontweight="bold")
    ax.legend(fontsize=10)
    return fig, ax


def plot_exponential(base=2, a=1.0, h=0.0, k=0.0, x_range=(-5, 5),
                     ax=None, figsize=(10, 5)):
    """
    Plot y = a * base^(x - h) + k alongside its parent y = base^x.

    Returns (fig, ax).
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    xs = np.linspace(x_range[0], x_range[1], 600)
    parent_ys = np.power(float(base), xs)
    transformed_ys = a * np.power(float(base), xs - h) + k

    ax.plot(xs, parent_ys, color="#aaaaaa", linewidth=1.5, linestyle="--",
            label=f"y = {base}^x  (parent)")
    ax.plot(xs, transformed_ys, color=KID_COLORS["blue"], linewidth=2.5,
            label=f"y = {a} · {base}^(x - {h}) + {k}")

    # Horizontal asymptote
    ax.axhline(k, color=KID_COLORS["orange"], linewidth=1.5, linestyle="--",
               alpha=0.8, label=f"Asymptote: y = {k}")

    ax.axhline(0, color="#555", linewidth=0.8)
    ax.axvline(0, color="#555", linewidth=0.8)
    ax.grid(True, alpha=0.3)
    ax.set_xlabel("x", fontsize=12)
    ax.set_ylabel("y", fontsize=12)
    ax.set_ylim(-10, 15)
    ax.legend(fontsize=10)

    formula = f"y = {a} · {base}^(x - {h}) + {k}"
    ax.set_title(f"Exponential Function: {formula}", fontsize=12, fontweight="bold")
    return fig, ax


def plot_logarithmic(base=10, a=1.0, h=0.0, k=0.0, x_range=(-0.5, 10),
                     ax=None, figsize=(10, 5)):
    """
    Plot y = a * log_base(x - h) + k alongside its parent y = log_base(x).

    Returns (fig, ax).
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    xs = np.linspace(max(x_range[0], h + 1e-4), x_range[1], 600)
    xs_parent = np.linspace(1e-4, x_range[1], 600)

    log_base = np.log(float(base))
    parent_ys = np.log(np.maximum(xs_parent, 1e-10)) / log_base
    transformed_ys = a * np.log(np.maximum(xs - h, 1e-10)) / log_base + k

    ax.plot(xs_parent, parent_ys, color="#aaaaaa", linewidth=1.5, linestyle="--",
            label=f"y = log_{base}(x)  (parent)")
    ax.plot(xs, transformed_ys, color=KID_COLORS["blue"], linewidth=2.5,
            label=f"y = {a} · log_{base}(x - {h}) + {k}")

    # Vertical asymptote
    if x_range[0] <= h <= x_range[1]:
        ax.axvline(h, color=KID_COLORS["red"], linewidth=1.5,
                   linestyle="--", alpha=0.8, label=f"VA: x = {h}")

    ax.axhline(0, color="#555", linewidth=0.8)
    ax.axvline(0, color="#555", linewidth=0.8)
    ax.grid(True, alpha=0.3)
    ax.set_xlabel("x", fontsize=12)
    ax.set_ylabel("y", fontsize=12)
    ax.set_xlim(x_range[0], x_range[1])
    ax.set_ylim(-8, 8)
    ax.legend(fontsize=10)

    formula = f"y = {a} · log_{base}(x - {h}) + {k}"
    ax.set_title(f"Logarithmic Function: {formula}", fontsize=12, fontweight="bold")
    return fig, ax


def annotate_key_features(ax, features_dict):
    """
    Add a text box of key features to the plot.

    Parameters
    ----------
    ax : matplotlib Axes
    features_dict : dict
        Keys and values to display (e.g. {"domain": "x > 0", "range": "all reals"}).
    """
    lines = [f"{k}: {v}" for k, v in features_dict.items()]
    text = "\n".join(lines)
    ax.text(0.02, 0.98, text, transform=ax.transAxes,
            fontsize=10, verticalalignment="top",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="lightyellow",
                      edgecolor="#999", alpha=0.9))

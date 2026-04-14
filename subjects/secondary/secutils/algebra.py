"""Algebra helpers for secondary math: equations, exponents, polynomials, factoring."""

import math
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Rectangle, FancyArrowPatch
import numpy as np
import sympy as sp

from mathcore.styles import KID_COLORS

# ---------------------------------------------------------------------------
# Exponent laws (Grade 10)
# ---------------------------------------------------------------------------

EXPONENT_LAWS = [
    ("Product Law",        "a^m * a^n = a^(m+n)",    "Add exponents when multiplying same base"),
    ("Quotient Law",       "a^m / a^n = a^(m-n)",    "Subtract exponents when dividing same base"),
    ("Power of a Power",   "(a^m)^n = a^(m*n)",      "Multiply exponents"),
    ("Power of a Product", "(ab)^n = a^n * b^n",     "Distribute exponent to each factor"),
    ("Power of a Quotient","(a/b)^n = a^n / b^n",    "Distribute exponent to numerator and denominator"),
    ("Zero Exponent",      "a^0 = 1  (a != 0)",      "Any non-zero base to the power 0 equals 1"),
    ("Negative Exponent",  "a^(-n) = 1/a^n",         "Flip to reciprocal for negative exponents"),
]


def apply_product_law(base, m, n):
    """Return simplified form of base^m * base^n as (base, m+n)."""
    return base, m + n


def apply_quotient_law(base, m, n):
    """Return simplified form of base^m / base^n as (base, m-n)."""
    return base, m - n


def apply_power_of_power(base, m, n):
    """Return simplified form of (base^m)^n as (base, m*n)."""
    return base, m * n


def simplify_negative_exponent(base, n):
    """
    Express base^(-n) as a fraction string.

    Returns '1/base^n' or '1/value' if base is numeric.
    """
    if n >= 0:
        return f"{base}^{n}"
    pos = -n
    if isinstance(base, (int, float)):
        denom = base ** pos
        return f"1/{denom}"
    return f"1/{base}^{pos}"


def draw_exponent_law(law_index=0, figsize=(9, 3)):
    """
    Visualise one of the EXPONENT_LAWS with a colour-coded example.

    Parameters
    ----------
    law_index : int
        Index into EXPONENT_LAWS (0-6).
    """
    name, formula, description = EXPONENT_LAWS[law_index % len(EXPONENT_LAWS)]

    fig, ax = plt.subplots(figsize=figsize)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4)
    ax.axis("off")

    ax.text(5, 3.5, name, fontsize=16, fontweight="bold",
            ha="center", va="center", color="#2c3e50")
    ax.text(5, 2.3, formula, fontsize=20, ha="center", va="center",
            fontfamily="monospace", color=KID_COLORS["blue"],
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#eaf4ff", edgecolor="#3498db"))
    ax.text(5, 1.0, description, fontsize=12, ha="center", va="center",
            color="#555", style="italic")

    fig.tight_layout()
    return fig, ax


# ---------------------------------------------------------------------------
# Real number / radical utilities (Grade 10)
# ---------------------------------------------------------------------------

def is_perfect_square(n):
    """Return True if n is a perfect square (non-negative integer)."""
    if n < 0:
        return False
    root = int(math.isqrt(n))
    return root * root == n


def classify_real_number(value):
    """
    Classify a number as natural, whole, integer, rational, or irrational.

    Returns a list of category strings that apply.
    """
    categories = []
    try:
        sym = sp.nsimplify(value, rational=True)
        if sym.is_rational:
            categories.append("Rational")
            if sym == int(sym):
                v = int(sym)
                if v >= 0:
                    categories.append("Whole")
                if v >= 1:
                    categories.append("Natural")
                categories.append("Integer")
        else:
            categories.append("Irrational")
        categories.append("Real")
    except Exception:
        categories.append("Real")
    return categories


# ---------------------------------------------------------------------------
# Polynomial utilities (Grade 10)
# ---------------------------------------------------------------------------

def parse_polynomial(expr_str):
    """Parse a polynomial string into a SymPy expression.  Variable is 'x'."""
    x = sp.Symbol("x")
    return sp.sympify(expr_str, locals={"x": x})


def polynomial_degree(expr_str):
    """Return the degree of a polynomial in x."""
    x = sp.Symbol("x")
    poly = sp.Poly(parse_polynomial(expr_str), x)
    return poly.degree()


def add_polynomials(p1_str, p2_str):
    """Add two polynomials. Returns simplified SymPy expression."""
    return sp.expand(parse_polynomial(p1_str) + parse_polynomial(p2_str))


def subtract_polynomials(p1_str, p2_str):
    """Subtract p2 from p1. Returns simplified SymPy expression."""
    return sp.expand(parse_polynomial(p1_str) - parse_polynomial(p2_str))


def multiply_polynomials(p1_str, p2_str):
    """Multiply two polynomials. Returns simplified SymPy expression."""
    return sp.expand(parse_polynomial(p1_str) * parse_polynomial(p2_str))


# ---------------------------------------------------------------------------
# Factoring utilities (Grade 10)
# ---------------------------------------------------------------------------

def gcf(numbers):
    """Return the greatest common factor of a list of integers."""
    result = abs(numbers[0])
    for n in numbers[1:]:
        result = math.gcd(result, abs(n))
    return result


def factor_polynomial(expr_str):
    """Fully factor a polynomial using SymPy. Returns a SymPy expression."""
    return sp.factor(parse_polynomial(expr_str))


def factor_gcf_str(coefficients):
    """
    Given a list of integer coefficients, return the GCF and the factored form.

    Example: [6, 9, 12] -> (3, [2, 3, 4])
    """
    g = gcf(coefficients)
    reduced = [c // g for c in coefficients]
    return g, reduced


def factor_trinomial(a, b, c):
    """
    Factor ax^2 + bx + c over the integers using SymPy.

    Returns a SymPy expression, or None if not factorable over rationals.
    """
    x = sp.Symbol("x")
    expr = a * x**2 + b * x + c
    factored = sp.factor(expr)
    if factored == expr:
        return None
    return factored


def difference_of_squares(a_coeff, b_coeff):
    """
    Factor a_coeff*x^2 - b_coeff (difference of squares form).

    Returns a SymPy expression.
    """
    x = sp.Symbol("x")
    expr = a_coeff * x**2 - b_coeff
    return sp.factor(expr)


def draw_algebra_tiles(a, b, c, figsize=(8, 5)):
    """
    Draw algebra tiles for ax^2 + bx + c.

    Each x^2 tile is a large square, each x tile is a rectangle,
    each unit tile is a small square. Positive tiles are blue, negative are red.

    Parameters
    ----------
    a, b, c : int
        Coefficients.  Only small values (|a|, |b|, |c| <= 6) look good.
    """
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_aspect("equal")
    ax.axis("off")

    pos_color = "#3498db"
    neg_color = "#e74c3c"
    edge_color = "#2c3e50"

    # Layout: x^2 tiles (3x3), x tiles (3x1), unit tiles (1x1)
    # Arrange left-to-right with spacing
    cursor_x = 0.3

    def draw_tile(left, bottom, w, h, color):
        ax.add_patch(Rectangle((left, bottom), w, h,
                                facecolor=color, edgecolor=edge_color, linewidth=1.5))

    # x^2 tiles
    for i in range(abs(a)):
        draw_tile(cursor_x + i * 3.4, 1.0, 3, 3,
                  pos_color if a > 0 else neg_color)
    if a != 0:
        label = "x\u00b2" if a > 0 else "-x\u00b2"
        ax.text(cursor_x + abs(a) * 3.4 / 2, 2.5, label,
                ha="center", fontsize=12, fontweight="bold", color="white")
        cursor_x += abs(a) * 3.4 + 0.3

    # x tiles
    for i in range(abs(b)):
        draw_tile(cursor_x + i * 1.2, 1.0, 1, 3,
                  pos_color if b > 0 else neg_color)
    if b != 0:
        label = "x" if b > 0 else "-x"
        ax.text(cursor_x + abs(b) * 1.2 / 2, 2.5, label,
                ha="center", fontsize=11, fontweight="bold", color="white")
        cursor_x += abs(b) * 1.2 + 0.3

    # Unit tiles
    for i in range(abs(c)):
        draw_tile(cursor_x + i * 1.1, 1.5, 1, 1,
                  pos_color if c > 0 else neg_color)
    if c != 0:
        cursor_x += abs(c) * 1.1 + 0.3

    # Title
    sign_b = "+" if b >= 0 else "-"
    sign_c = "+" if c >= 0 else "-"
    title = f"{a}x\u00b2 {sign_b} {abs(b)}x {sign_c} {abs(c)}"
    ax.set_title(f"Algebra Tiles: {title}", fontsize=14, fontweight="bold", pad=12)

    ax.set_xlim(0, max(cursor_x + 0.5, 5))
    ax.set_ylim(0, 5)
    fig.tight_layout()
    return fig, ax


def solve_linear_equation(a, b, c, d):
    """
    Solve ax + b = cx + d for x.

    Returns (x, steps) where steps is a list of description strings.
    """
    steps = [f"Start: {a}x + {b} = {c}x + {d}"]

    # Move variables to left
    new_a = a - c
    if c != 0:
        if c > 0:
            steps.append(f"Subtract {c}x from both sides: {new_a}x + {b} = {d}")
        else:
            steps.append(f"Add {-c}x to both sides: {new_a}x + {b} = {d}")

    # Move constants to right
    new_d = d - b
    if b != 0:
        if b > 0:
            steps.append(f"Subtract {b} from both sides: {new_a}x = {new_d}")
        else:
            steps.append(f"Add {-b} to both sides: {new_a}x = {new_d}")

    # Divide by coefficient
    if new_a == 0:
        if new_d == 0:
            steps.append("Result: 0 = 0, infinitely many solutions")
            return None, steps
        steps.append(f"Result: 0 = {new_d}, no solution")
        return None, steps

    x = new_d / new_a
    if x == int(x):
        x = int(x)
    steps.append(f"Divide both sides by {new_a}: x = {x}")
    return x, steps


def solve_equation_with_parens(a, b, c, d):
    """
    Solve a(x + b) = c(x + d) style equations step by step.

    Returns (x, steps).
    """
    steps = [f"Start: {a}(x + {b}) = {c}(x + {d})"]

    # Distribute
    left_b = a * b
    right_d = c * d
    steps.append(f"Distribute both sides: {a}x + {left_b} = {c}x + {right_d}")

    x, sub_steps = solve_linear_equation(a, left_b, c, right_d)
    steps.extend(sub_steps[1:])
    return x, steps


def draw_balance_scale(left_expr, right_expr, ax=None, figsize=(10, 4),
                        title=""):
    """
    Draw a balance scale with an expression on each side.

    Parameters
    ----------
    left_expr, right_expr : str
        Expression strings to show on each pan (e.g., '2x + 3', '11').
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    # Beam
    ax.plot([-4, 4], [0, 0], color="#333", linewidth=4)
    # Fulcrum
    ax.plot([-0.4, 0, 0.4], [-1, 0, -1], color="#333", linewidth=3)
    # Base
    ax.plot([-1, 1], [-1, -1], color="#333", linewidth=4)

    # Left pan
    ax.add_patch(Rectangle((-3.5, 0.02), 2.5, 0.2,
                            facecolor="#999", edgecolor="#333", linewidth=1.5))
    ax.text(-2.25, 0.8, left_expr, fontsize=22, ha="center",
            fontweight="bold", color=KID_COLORS["blue"])

    # Right pan
    ax.add_patch(Rectangle((1, 0.02), 2.5, 0.2,
                            facecolor="#999", edgecolor="#333", linewidth=1.5))
    ax.text(2.25, 0.8, right_expr, fontsize=22, ha="center",
            fontweight="bold", color=KID_COLORS["red"])

    # Equals sign
    ax.text(0, 1.6, "=", fontsize=30, ha="center", fontweight="bold",
            color="#333")

    ax.set_xlim(-5, 5)
    ax.set_ylim(-1.5, 2.3)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)

    return fig, ax


def format_linear_side(coeff, const):
    """Format a linear expression as a clean string.

    format_linear_side(2, 3) -> '2x + 3'
    format_linear_side(2, -3) -> '2x - 3'
    format_linear_side(1, 0) -> 'x'
    format_linear_side(0, 5) -> '5'
    """
    if coeff == 0:
        return str(const)
    coeff_str = "" if coeff == 1 else ("-" if coeff == -1 else str(coeff))
    result = f"{coeff_str}x"
    if const > 0:
        result += f" + {const}"
    elif const < 0:
        result += f" - {abs(const)}"
    return result


def check_solution(a, b, c, d, x):
    """Verify that x satisfies ax + b = cx + d. Returns (left, right, matches)."""
    left = a * x + b
    right = c * x + d
    return left, right, abs(left - right) < 1e-9


# ---------------------------------------------------------------------------
# Inequality helpers (Grade 9)
# ---------------------------------------------------------------------------

def solve_inequality(a, b, c, symbol):
    """
    Solve a linear inequality: a*x + b <symbol> c.

    symbol must be one of '<', '<=', '>', '>='.
    Returns (x_val, direction, inclusive, steps).
    direction is 'left' (x is less) or 'right' (x is greater).

    Example: solve_inequality(2, 3, 7, '<') solves 2x + 3 < 7 -> x < 2
    """
    steps = [f"Start: {a}x + {b} {symbol} {c}"]

    rhs = c - b
    if b != 0:
        op = "Subtract" if b > 0 else "Add"
        val = abs(b)
        steps.append(f"{op} {val} from both sides: {a}x {symbol} {rhs}")

    if a == 0:
        return None, None, None, steps

    x_val = rhs / a
    if x_val == int(x_val):
        x_val = int(x_val)

    # Flip inequality when dividing by a negative number
    flip = a < 0
    sym_map = {"<": "left", "<=": "left", ">": "right", ">=": "right"}
    inclusive_map = {"<": False, "<=": True, ">": False, ">=": True}
    flipped_sym = {"<": ">", "<=": ">=", ">": "<", ">=": "<="}

    final_sym = flipped_sym[symbol] if flip else symbol
    direction = sym_map[final_sym]
    inclusive = inclusive_map[final_sym]

    if flip:
        steps.append(f"Divide both sides by {a} (negative, flip inequality): x {final_sym} {x_val}")
    else:
        steps.append(f"Divide both sides by {a}: x {final_sym} {x_val}")

    return x_val, direction, inclusive, steps


def draw_inequality_number_line(x_val, direction, inclusive,
                                 ax=None, figsize=(10, 3), title=""):
    """
    Draw a linear inequality solution on a number line.

    direction: 'left' (x < x_val) or 'right' (x > x_val).
    inclusive: True for <= or >=, False for < or >.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    span = max(5, abs(x_val) + 4)
    lo = int(x_val - span)
    hi = int(x_val + span)

    ax.set_xlim(lo - 1, hi + 1)
    ax.set_ylim(-1.5, 1.5)
    ax.axhline(0, color="#333", linewidth=2)

    # Tick marks and labels
    for k in range(lo - 1, hi + 2):
        ax.plot([k, k], [-0.15, 0.15], color="#666", linewidth=1)
        ax.text(k, -0.45, str(k), ha="center", va="top", fontsize=10, color="#666")

    # Arrow showing solution region
    arrow_color = KID_COLORS["blue"]
    if direction == "left":
        ax.annotate("", xy=(lo - 0.5, 0), xytext=(x_val, 0),
                    arrowprops=dict(arrowstyle="-|>", color=arrow_color, lw=3))
    else:
        ax.annotate("", xy=(hi + 0.5, 0), xytext=(x_val, 0),
                    arrowprops=dict(arrowstyle="-|>", color=arrow_color, lw=3))

    # Boundary circle: filled = inclusive, open = exclusive
    fc = arrow_color if inclusive else "white"
    ax.plot(x_val, 0, "o", markersize=14, color=fc,
            markeredgecolor=arrow_color, markeredgewidth=3, zorder=5)
    ax.text(x_val, 0.55, str(x_val), ha="center", fontsize=13,
            fontweight="bold", color=arrow_color)

    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=13, fontweight="bold", pad=10)

    return fig, ax


# ---------------------------------------------------------------------------
# Grade 11: radical expressions
# ---------------------------------------------------------------------------

def simplify_radical(n):
    """
    Simplify sqrt(n) to the form a*sqrt(b) where b has no perfect-square factors.

    Returns (a, b, display_string).
    Example: simplify_radical(72) -> (6, 2, '6*sqrt(2)')
    """
    if n < 0:
        raise ValueError("Cannot simplify sqrt of negative number (real numbers only)")
    if n == 0:
        return 0, 0, "0"
    # Pull out perfect-square factors
    a = 1
    remaining = n
    for factor in range(2, int(math.isqrt(n)) + 1):
        while remaining % (factor * factor) == 0:
            a *= factor
            remaining //= (factor * factor)
    if remaining == 1:
        return a, 1, str(a)
    if a == 1:
        return 1, remaining, f"sqrt({remaining})"
    return a, remaining, f"{a}*sqrt({remaining})"


def simplify_radical_steps(n):
    """Return a list of step strings explaining how to simplify sqrt(n)."""
    a, b, result = simplify_radical(n)
    steps = [f"Simplify sqrt({n})"]
    # Find all perfect-square factors used
    pulled = []
    remaining = n
    for factor in range(2, int(math.isqrt(n)) + 1):
        while remaining % (factor * factor) == 0:
            pulled.append(factor)
            remaining //= (factor * factor)
    if not pulled:
        steps.append(f"  {n} has no perfect-square factors")
        steps.append(f"  sqrt({n}) is already simplified")
    else:
        sq_product = " x ".join(f"{p}^2" for p in pulled)
        steps.append(f"  Factor: {n} = {sq_product} x {remaining}")
        steps.append(f"  sqrt({n}) = sqrt({' x '.join(str(p*p) for p in pulled)} x {remaining})")
        steps.append(f"  = {' x '.join(str(p) for p in pulled)} x sqrt({remaining})")
        steps.append(f"  = {result}")
    return steps


def add_radicals(terms):
    """
    Add like radicals given as (coefficient, radicand) pairs.

    Example: add_radicals([(3, 5), (2, 5), (-1, 5)]) -> 4*sqrt(5)
    Returns (net_coeff, radicand, display_string).
    Raises ValueError if radicands differ.
    """
    if not terms:
        return 0, 0, "0"
    radicand = terms[0][1]
    if any(t[1] != radicand for t in terms):
        raise ValueError("Can only add radicals with the same radicand (like radicals)")
    net = sum(t[0] for t in terms)
    if net == 0:
        return 0, radicand, "0"
    if radicand == 1:
        return net, 1, str(net)
    return net, radicand, f"{net}*sqrt({radicand})"


def multiply_radicals(a1, n1, a2, n2):
    """
    Multiply a1*sqrt(n1) by a2*sqrt(n2).

    Returns (coefficient, radicand, simplified_string).
    """
    coeff = a1 * a2
    radicand = n1 * n2
    c, r, s = simplify_radical(radicand)
    final_coeff = coeff * c
    if r == 1:
        return final_coeff, 1, str(final_coeff)
    return final_coeff, r, f"{final_coeff}*sqrt({r})"


def rationalize_denominator(numerator, denominator_radicand):
    """
    Rationalize a fraction numerator / sqrt(denominator_radicand).

    Returns (new_numerator_str, new_denominator_int, display_string).
    Example: rationalize_denominator(3, 5) -> '3*sqrt(5)', 5, '3*sqrt(5)/5'
    """
    d = denominator_radicand
    new_num = f"{numerator}*sqrt({d})" if numerator != 1 else f"sqrt({d})"
    new_den = d
    # Simplify by GCF if numerator is int
    if isinstance(numerator, (int, float)) and d % math.gcd(int(numerator), d) == 0:
        g = math.gcd(int(abs(numerator)), d)
        n_simplified = int(numerator) // g
        d_simplified = d // g
        if n_simplified == 1 and d_simplified == 1:
            return f"sqrt({d})", 1, f"sqrt({d})"
        elif d_simplified == 1:
            return f"{n_simplified}*sqrt({d})", 1, f"{n_simplified}*sqrt({d})"
        else:
            num_str = f"sqrt({d})" if n_simplified == 1 else f"{n_simplified}*sqrt({d})"
            return num_str, d_simplified, f"{num_str}/{d_simplified}"
    return new_num, new_den, f"{new_num}/{new_den}"


def solve_radical_equation_steps(a, b, c):
    """
    Solve sqrt(ax + b) = c, showing steps.

    Returns (solution_or_None, steps_list).
    """
    steps = [f"Solve: sqrt({a}x + {b}) = {c}"]
    if c < 0:
        steps.append("  No solution: square root cannot equal a negative number")
        return None, steps
    steps.append(f"  Square both sides: {a}x + {b} = {c}^2 = {c**2}")
    rhs = c ** 2
    steps.append(f"  Solve: {a}x = {rhs} - {b} = {rhs - b}")
    if a == 0:
        steps.append("  No unique solution (a = 0)")
        return None, steps
    x = (rhs - b) / a
    steps.append(f"  x = {rhs - b} / {a} = {x:.4g}")
    # Verify (check for extraneous roots)
    check_val = a * x + b
    if check_val < 0:
        steps.append(f"  Check: {a}({x:.4g}) + {b} = {check_val:.4g} < 0 -- extraneous root, no solution")
        return None, steps
    lhs_check = math.sqrt(check_val)
    steps.append(f"  Check: sqrt({a}({x:.4g}) + {b}) = sqrt({check_val:.4g}) = {lhs_check:.4g} = {c} (confirmed)")
    return x, steps


# ---------------------------------------------------------------------------
# Grade 11: rational expressions
# ---------------------------------------------------------------------------

def factor_and_simplify_rational(numerator_expr, denominator_expr):
    """
    Factor and simplify a rational expression using SymPy.

    Parameters are string expressions in x, e.g. 'x**2 - 4', 'x - 2'.
    Returns (original, factored_num, factored_den, simplified, restrictions).
    """
    x = sp.Symbol("x")
    num = sp.sympify(numerator_expr, locals={"x": x})
    den = sp.sympify(denominator_expr, locals={"x": x})
    fn = sp.factor(num)
    fd = sp.factor(den)
    simplified = sp.simplify(num / den)
    simplified_cancel = sp.cancel(num / den)
    # Find restrictions (where denominator = 0)
    restrictions = sp.solve(den, x)
    return {
        "original": f"({num}) / ({den})",
        "factored": f"({fn}) / ({fd})",
        "simplified": str(simplified_cancel),
        "restrictions": [str(r) for r in restrictions],
    }


def add_rational_expressions(num1, den1, num2, den2):
    """
    Add two rational expressions num1/den1 + num2/den2.

    All parameters are string expressions in x.
    Returns (result_numerator, result_denominator, simplified_str).
    """
    x = sp.Symbol("x")
    n1 = sp.sympify(num1, locals={"x": x})
    d1 = sp.sympify(den1, locals={"x": x})
    n2 = sp.sympify(num2, locals={"x": x})
    d2 = sp.sympify(den2, locals={"x": x})
    result = sp.cancel(n1 / d1 + n2 / d2)
    num_r, den_r = sp.fraction(result)
    return sp.expand(num_r), sp.expand(den_r), str(result)


def solve_rational_equation_steps(num_expr, den_expr, rhs_val=0):
    """
    Solve num_expr / den_expr = rhs_val using SymPy, showing key steps.

    Parameters are strings in x; rhs_val is a number.
    Returns (solutions, steps).
    """
    x = sp.Symbol("x")
    num = sp.sympify(num_expr, locals={"x": x})
    den = sp.sympify(den_expr, locals={"x": x})
    equation = sp.Eq(num / den, rhs_val)
    restrictions = sp.solve(den, x)

    steps = [
        f"Solve: ({num_expr}) / ({den_expr}) = {rhs_val}",
        f"Restrictions (denominator = 0): x ≠ {', '.join(str(r) for r in restrictions)}" if restrictions else "No restrictions",
        f"Multiply both sides by ({den_expr}):",
        f"  {num_expr} = {rhs_val} * ({den_expr})",
    ]
    solutions = sp.solve(num - rhs_val * den, x)
    valid = [s for s in solutions if s not in restrictions]
    steps.append(f"Solutions: {[str(s) for s in solutions]}")
    if len(valid) < len(solutions):
        excluded = [s for s in solutions if s in restrictions]
        steps.append(f"Extraneous (excluded): {[str(s) for s in excluded]}")
    steps.append(f"Valid solutions: {[str(s) for s in valid]}")
    return valid, steps

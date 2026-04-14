"""Beginning algebra helpers: order of operations, patterns, variables."""

import re
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch

from mathcore.styles import KID_COLORS, KID_COLOR_CYCLE


def evaluate_with_steps(expression):
    """
    Evaluate a BEDMAS expression and record each step.

    Returns a list of (description, expression_after_step, result_or_None).
    Only supports + - * / ** parentheses and non-negative integers.

    Example: "2 + 3 * 4"
        -> [("Start", "2 + 3 * 4", None),
            ("Multiply: 3 * 4 = 12", "2 + 12", 12),
            ("Add: 2 + 12 = 14", "14", 14)]
    """
    expr = expression.replace(" ", "")
    steps = [("Start", expression, None)]

    def apply_inner_parens(e):
        # Find innermost parentheses
        m = re.search(r"\(([^()]+)\)", e)
        if not m:
            return None
        inner = m.group(1)
        result, sub_steps = _evaluate_flat(inner)
        new_expr = e[:m.start()] + _fmt(result) + e[m.end():]
        return new_expr, sub_steps, inner, result

    def _evaluate_flat(e):
        """Evaluate expression without parentheses, returning (final_value, list_of_intermediate_steps)."""
        sub = []
        current = e

        # Multiplication/division (left to right)
        # Use positive-number-only regex to avoid capturing subtraction as negative.
        while True:
            m = re.search(r"(\d+(?:\.\d+)?)([*/])(\d+(?:\.\d+)?)", current)
            if not m:
                break
            a = float(m.group(1))
            op = m.group(2)
            b = float(m.group(3))
            if op == "*":
                result = a * b
                desc = f"Multiply: {m.group(1)} × {m.group(3)} = {_fmt(result)}"
            else:
                result = a / b
                desc = f"Divide: {m.group(1)} ÷ {m.group(3)} = {_fmt(result)}"
            new_current = current[:m.start()] + _fmt(result) + current[m.end():]
            sub.append((desc, new_current, result))
            current = new_current

        # Addition/subtraction (left to right)
        while True:
            m = re.search(r"(\d+(?:\.\d+)?)([+\-])(\d+(?:\.\d+)?)", current)
            if not m:
                break
            a = float(m.group(1))
            op = m.group(2)
            b = float(m.group(3))
            if op == "+":
                result = a + b
                desc = f"Add: {m.group(1)} + {m.group(3)} = {_fmt(result)}"
            else:
                result = a - b
                desc = f"Subtract: {m.group(1)} - {m.group(3)} = {_fmt(result)}"
            new_current = current[:m.start()] + _fmt(result) + current[m.end():]
            sub.append((desc, new_current, result))
            current = new_current

        try:
            return float(current), sub
        except ValueError:
            return None, sub

    def _fmt(v):
        if v == int(v):
            return str(int(v))
        return str(v)

    # Handle parentheses first (innermost outward)
    current_full = expr
    while "(" in current_full:
        res = apply_inner_parens(current_full)
        if res is None:
            break
        new_full, sub_steps, inner, result = res
        for desc, _, _ in sub_steps:
            # Don't add inner-substep displays to top level; just describe
            pass
        steps.append((f"Solve parentheses: ({inner}) = {_fmt(result)}",
                      new_full, result))
        current_full = new_full

    # Now evaluate remaining flat expression
    final, sub_steps = _evaluate_flat(current_full)
    for desc, new_expr, res in sub_steps:
        steps.append((desc, new_expr, res))

    return steps


def draw_pattern(sequence, ax=None, figsize=(11, 3), title=""):
    """
    Visualize a numeric pattern/sequence as circles with labels.

    sequence: list of numbers
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    n = len(sequence)
    x_positions = np.arange(n) * 2

    for i, val in enumerate(sequence):
        color = KID_COLOR_CYCLE[i % len(KID_COLOR_CYCLE)]
        circ = Circle((x_positions[i], 0), 0.6,
                      facecolor=color, alpha=0.4,
                      edgecolor=color, linewidth=2)
        ax.add_patch(circ)
        ax.text(x_positions[i], 0, str(val),
                ha="center", va="center",
                fontsize=18, fontweight="bold", color="#333")
        ax.text(x_positions[i], -1, f"Term {i+1}",
                ha="center", fontsize=10, color="#666")

    # Arrows showing the difference
    if n > 1:
        for i in range(n - 1):
            diff = sequence[i + 1] - sequence[i]
            xm = (x_positions[i] + x_positions[i + 1]) / 2
            ax.annotate(
                "", xy=(x_positions[i + 1] - 0.7, 0.8),
                xytext=(x_positions[i] + 0.7, 0.8),
                arrowprops=dict(arrowstyle="->", color="#666", lw=1.5))
            sign = "+" if diff >= 0 else ""
            ax.text(xm, 1.0, f"{sign}{diff}",
                    ha="center", fontsize=11, color=KID_COLORS["purple"],
                    fontweight="bold")

    ax.set_xlim(-1.5, (n - 1) * 2 + 1.5)
    ax.set_ylim(-1.8, 1.8)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=10)

    return fig, ax


def draw_variable_equation(left_expr, right_val, ax=None, figsize=(10, 3),
                            title=""):
    """
    Visualize a simple one-variable equation like "x + 5 = 12" as a balance scale.
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    # Fulcrum/beam
    ax.plot([-3, 3], [0, 0], color="#333", linewidth=4)
    ax.plot([-0.3, 0, 0.3], [-0.8, 0, -0.8], color="#333", linewidth=3)

    # Left pan
    ax.add_patch(Rectangle((-2.8, 0.02), 1.6, 0.15,
                            facecolor="#999", edgecolor="#333"))
    ax.text(-2, 0.7, left_expr, fontsize=22, ha="center", fontweight="bold",
            color=KID_COLORS["blue"])

    # Right pan
    ax.add_patch(Rectangle((1.2, 0.02), 1.6, 0.15,
                            facecolor="#999", edgecolor="#333"))
    ax.text(2, 0.7, str(right_val), fontsize=22, ha="center", fontweight="bold",
            color=KID_COLORS["red"])

    # Equals sign
    ax.text(0, 1.4, "=", fontsize=28, ha="center", fontweight="bold",
            color="#333")

    ax.set_xlim(-4, 4)
    ax.set_ylim(-1.2, 2)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)

    return fig, ax


def solve_one_step_equation(a, op, b):
    """
    Solve a one-step equation like x + a = b (or x - a = b, x * a = b, x / a = b).

    Returns (x_value, step_description).
    """
    if op == "+":
        x = b - a
        return x, f"x + {a} = {b} → x = {b} - {a} = {x}"
    elif op == "-":
        x = b + a
        return x, f"x - {a} = {b} → x = {b} + {a} = {x}"
    elif op == "*":
        x = b / a
        return x, f"x × {a} = {b} → x = {b} ÷ {a} = {x}"
    elif op == "/":
        x = b * a
        return x, f"x ÷ {a} = {b} → x = {b} × {a} = {x}"
    raise ValueError(f"Unknown operator: {op}")


def pattern_rule(sequence):
    """
    Try to find an arithmetic or geometric rule for a sequence.

    Returns a string describing the rule or 'Unknown pattern'.
    """
    if len(sequence) < 2:
        return "Need at least 2 terms"

    diffs = [sequence[i + 1] - sequence[i] for i in range(len(sequence) - 1)]
    if all(d == diffs[0] for d in diffs):
        if diffs[0] >= 0:
            return f"Add {diffs[0]} each time"
        else:
            return f"Subtract {-diffs[0]} each time"

    if all(sequence[i] != 0 for i in range(len(sequence) - 1)):
        ratios = [sequence[i + 1] / sequence[i] for i in range(len(sequence) - 1)]
        if all(abs(r - ratios[0]) < 1e-9 for r in ratios):
            r = ratios[0]
            if r == int(r):
                return f"Multiply by {int(r)} each time"
            return f"Multiply by {r} each time"

    return "Unknown pattern"


def solve_two_step_equation(coeff, op1, const, op2, rhs):
    """
    Solve a two-step equation of the form: coeff × x op1 const = rhs
    or more commonly: coeff * x + const = rhs.

    Parameters
    ----------
    coeff : number
        Coefficient of x.
    op1 : str
        '*' (usually implicit; always '*' for two-step form).
    const : number
        The constant term.
    op2 : str
        '+' or '-' between coeff*x and const.
    rhs : number
        Right-hand side of the equation.

    Returns
    -------
    (x_value, list_of_step_descriptions)

    Example: solve_two_step_equation(2, '*', 3, '+', 11)
        solves "2x + 3 = 11" → returns (4, [steps])
    """
    steps = []
    eq_str = f"{coeff}x {op2} {const} = {rhs}"
    steps.append(f"Start: {eq_str}")

    # Step 1: undo op2 (add/subtract const)
    if op2 == "+":
        new_rhs = rhs - const
        steps.append(f"Subtract {const} from both sides: {coeff}x = {new_rhs}")
    elif op2 == "-":
        new_rhs = rhs + const
        steps.append(f"Add {const} to both sides: {coeff}x = {new_rhs}")
    else:
        raise ValueError(f"Unknown op2: {op2}")

    # Step 2: divide by coeff
    if coeff == 0:
        raise ValueError("Coefficient cannot be zero")
    x = new_rhs / coeff
    if x == int(x):
        x = int(x)
    steps.append(f"Divide both sides by {coeff}: x = {x}")

    return x, steps


def draw_two_step_equation(coeff, op2, const, rhs, ax=None, figsize=(10, 3),
                            title=""):
    """
    Draw a two-step equation like '2x + 3 = 11' as a balance scale.
    """
    from matplotlib.patches import Rectangle
    if ax is None:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.figure

    # Fulcrum/beam
    ax.plot([-3.5, 3.5], [0, 0], color="#333", linewidth=4)
    ax.plot([-0.3, 0, 0.3], [-0.8, 0, -0.8], color="#333", linewidth=3)

    # Left pan
    ax.add_patch(Rectangle((-3.3, 0.02), 2.1, 0.15,
                            facecolor="#999", edgecolor="#333"))
    coeff_str = "" if coeff == 1 else str(coeff)
    left_expr = f"{coeff_str}x {op2} {const}"
    ax.text(-2.25, 0.7, left_expr, fontsize=22, ha="center",
            fontweight="bold", color=KID_COLORS["blue"])

    # Right pan
    ax.add_patch(Rectangle((1.2, 0.02), 2.1, 0.15,
                            facecolor="#999", edgecolor="#333"))
    ax.text(2.25, 0.7, str(rhs), fontsize=22, ha="center",
            fontweight="bold", color=KID_COLORS["red"])

    # Equals sign
    ax.text(0, 1.4, "=", fontsize=28, ha="center", fontweight="bold",
            color="#333")

    ax.set_xlim(-4.5, 4.5)
    ax.set_ylim(-1.2, 2)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    if title:
        ax.set_title(title, fontsize=14, fontweight="bold", pad=15)

    return fig, ax


def linear_relation_table(slope, intercept, x_values=None):
    """
    Compute a table of (x, y) pairs for the linear relation y = slope*x + intercept.

    Returns a list of (x, y) tuples.
    """
    if x_values is None:
        x_values = list(range(0, 6))
    return [(x, slope * x + intercept) for x in x_values]


def draw_linear_relation(slope, intercept, x_values=None, figsize=(12, 5),
                          title=""):
    """
    Show a linear relation as a t-chart on the left and a graph on the right.

    y = slope*x + intercept
    """
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle

    if x_values is None:
        x_values = list(range(0, 6))

    table = linear_relation_table(slope, intercept, x_values)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize,
                                     gridspec_kw={"width_ratios": [1, 2]})

    # Left: t-chart
    ax1.set_xlim(0, 3)
    ax1.set_ylim(-0.5, len(table) + 1.5)
    ax1.axis("off")

    ax1.text(0.6, len(table) + 0.8, "x", ha="center", fontsize=16,
             fontweight="bold", color=KID_COLORS["red"])
    ax1.text(2.2, len(table) + 0.8, "y", ha="center", fontsize=16,
             fontweight="bold", color=KID_COLORS["blue"])
    ax1.plot([0.1, 2.9], [len(table) + 0.4, len(table) + 0.4],
             color="#333", linewidth=2)
    ax1.plot([1.4, 1.4], [-0.3, len(table) + 1.2], color="#333", linewidth=2)

    for i, (x, y) in enumerate(table):
        row_y = len(table) - 1 - i
        color = KID_COLOR_CYCLE[i % len(KID_COLOR_CYCLE)]
        ax1.add_patch(Rectangle((0.1, row_y - 0.1), 2.8, 0.8,
                                  facecolor=color, alpha=0.15))
        y_str = str(int(y)) if y == int(y) else f"{y:.1f}"
        ax1.text(0.6, row_y + 0.3, str(x), ha="center", va="center",
                 fontsize=14, fontweight="bold")
        ax1.text(2.2, row_y + 0.3, y_str, ha="center", va="center",
                 fontsize=14, fontweight="bold")

    # Right: graph
    xs = [t[0] for t in table]
    ys = [t[1] for t in table]
    ax2.plot(xs, ys, "o-", color=KID_COLORS["blue"],
              linewidth=2.5, markersize=10,
              markerfacecolor=KID_COLORS["blue"],
              markeredgecolor="#333", markeredgewidth=1.5)

    ax2.grid(True, alpha=0.3)
    ax2.axhline(y=0, color="#666", linewidth=0.8)
    ax2.axvline(x=0, color="#666", linewidth=0.8)
    ax2.set_xlabel("x", fontsize=12, fontweight="bold")
    ax2.set_ylabel("y", fontsize=12, fontweight="bold")
    ax2.set_title("Graph", fontsize=13, fontweight="bold")

    rule_str = f"y = {slope}x"
    if intercept > 0:
        rule_str += f" + {intercept}"
    elif intercept < 0:
        rule_str += f" - {abs(intercept)}"
    ax2.text(0.98, 0.02, rule_str, transform=ax2.transAxes,
             ha="right", va="bottom", fontsize=14, fontweight="bold",
             color=KID_COLORS["purple"],
             bbox=dict(boxstyle="round,pad=0.3", facecolor="#fffacd"))

    if title:
        fig.suptitle(title, fontsize=15, fontweight="bold")
    fig.tight_layout()
    return fig, (ax1, ax2)

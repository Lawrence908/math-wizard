"""
techniques.py -- Integration by parts, numerical methods, partial fractions,
                 trigonometric substitution, and improper integrals.
"""

import numpy as np
import matplotlib.pyplot as plt
import sympy as sp


def ibp_table(u_expr, dv_expr, var=None, n_rows=4):
    """
    Build the IBP 'tabular' table: alternating derivatives of u and integrals of dv.

    Parameters
    ----------
    u_expr, dv_expr : sympy expressions
    var : sympy Symbol (default x)
    n_rows : int -- number of D/I rows to show

    Returns
    -------
    list of (sign, D_k, I_k) tuples
    """
    if var is None:
        var = sp.Symbol('x')
    rows = []
    sign = 1
    u = u_expr
    dv = dv_expr
    v = sp.integrate(dv, var)
    for _ in range(n_rows):
        rows.append((sign, sp.simplify(u), sp.simplify(v)))
        sign *= -1
        u = sp.diff(u, var)
        v = sp.integrate(v, var)
        if u == 0:
            break
    return rows


def ibp_steps(u_expr, dv_expr, var=None):
    """
    Return a list of strings showing the full IBP working.

    Returns (steps, result_expr)
    """
    if var is None:
        var = sp.Symbol('x')
    x = var
    u = u_expr
    dv = dv_expr
    du = sp.diff(u, x)
    v = sp.integrate(dv, x)
    residual = sp.integrate(v * du, x)
    result = sp.simplify(u * v - residual)

    steps = [
        f"u = {sp.latex(u)}          dv = {sp.latex(dv)} dx",
        f"du = {sp.latex(du)} dx     v = {sp.latex(v)}",
        f"∫u dv = uv - ∫v du",
        f"      = {sp.latex(u)} · {sp.latex(v)} - ∫{sp.latex(v)} · {sp.latex(du)} dx",
        f"      = {sp.latex(sp.simplify(u * v))} - ∫{sp.latex(sp.simplify(v * du))} dx",
        f"      = {sp.latex(result)} + C",
    ]
    return steps, result


def numerical_integration(f, a, b, n, method='midpoint'):
    """
    Compute a numerical integral using midpoint, trapezoid, or Simpson's rule.

    Returns (approximation, x_nodes, f_values)
    """
    xs = np.linspace(a, b, n + 1)
    ys = np.array([f(xi) for xi in xs])
    dx = (b - a) / n

    if method == 'midpoint':
        mids = (xs[:-1] + xs[1:]) / 2
        approx = dx * sum(f(m) for m in mids)
        return approx, mids, np.array([f(m) for m in mids])
    elif method == 'trapezoid':
        approx = dx * (ys[0] / 2 + ys[-1] / 2 + np.sum(ys[1:-1]))
        return approx, xs, ys
    elif method == 'simpson':
        if n % 2 != 0:
            n += 1
            xs = np.linspace(a, b, n + 1)
            ys = np.array([f(xi) for xi in xs])
            dx = (b - a) / n
        coeffs = np.ones(n + 1)
        coeffs[1:-1:2] = 4
        coeffs[2:-2:2] = 2
        approx = dx / 3 * np.dot(coeffs, ys)
        return approx, xs, ys
    else:
        raise ValueError(f"Unknown method: {method}")


def draw_numerical_method(f, a, b, n, method='trapezoid', exact=None,
                          ax=None, figsize=(10, 5)):
    """Draw the geometric picture of a numerical integration method."""
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    xs_curve = np.linspace(a, b, 500)
    ax.plot(xs_curve, [f(x) for x in xs_curve], 'k-', linewidth=2, label='f(x)')

    approx, x_nodes, y_nodes = numerical_integration(f, a, b, n, method)
    dx = (b - a) / n
    color = {'midpoint': '#3498db', 'trapezoid': '#e67e22', 'simpson': '#9b59b6'}[method]

    if method == 'midpoint':
        for xi, yi in zip(x_nodes, y_nodes):
            rect = plt.Rectangle((xi - dx / 2, 0), dx, yi,
                                  facecolor=color, alpha=0.4, edgecolor='#2c3e50', linewidth=0.8)
            ax.add_patch(rect)
    elif method == 'trapezoid':
        xs_n = np.linspace(a, b, n + 1)
        ys_n = np.array([f(x) for x in xs_n])
        for i in range(n):
            ax.fill_between([xs_n[i], xs_n[i+1]], [ys_n[i], ys_n[i+1]], 0,
                            alpha=0.4, color=color)
            ax.plot([xs_n[i], xs_n[i+1]], [ys_n[i], ys_n[i+1]], color=color, linewidth=1)
    elif method == 'simpson':
        xs_n = np.linspace(a, b, n + 1)
        for i in range(0, n, 2):
            # Draw parabola through three points
            x0, x1, x2 = xs_n[i], xs_n[i+1], xs_n[i+2]
            y0, y1, y2 = f(x0), f(x1), f(x2)
            coeffs = np.polyfit([x0, x1, x2], [y0, y1, y2], 2)
            xp = np.linspace(x0, x2, 50)
            yp = np.polyval(coeffs, xp)
            ax.fill_between(xp, 0, yp, alpha=0.35, color=color)
            ax.plot(xp, yp, color=color, linewidth=1)

    error_str = f'  |  Error = {abs(approx - exact):.5f}' if exact is not None else ''
    ax.set_title(f'{method.capitalize()} Rule (n={n})  |  Approx = {approx:.5f}{error_str}',
                 fontsize=11, fontweight='bold')
    ax.set_xlabel('x', fontsize=12)
    ax.axhline(0, color='k', linewidth=0.5)
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=11)

    if created:
        return fig, ax
    return approx


def partial_fraction_decompose(numerator_str, denominator_str):
    """
    Symbolically decompose a rational function into partial fractions.

    Parameters
    ----------
    numerator_str, denominator_str : str -- e.g. '1', '(x-1)*(x-2)'

    Returns
    -------
    (apart_expr, integral_expr, steps) -- SymPy expressions and list of step strings
    """
    x = sp.Symbol('x')
    num = sp.sympify(numerator_str)
    den = sp.sympify(denominator_str)
    rational = num / den
    apart = sp.apart(rational, x)
    integral = sp.integrate(apart, x)

    steps = [
        f"f(x) = {sp.latex(sp.simplify(rational))}",
        f"Partial fraction decomposition:",
        f"     = {sp.latex(apart)}",
        f"Integral:",
        f"∫ f(x) dx = {sp.latex(integral)} + C",
    ]
    return apart, integral, steps


def draw_improper_convergence(f, a, t_vals, ax=None, figsize=(10, 5),
                              label='f(x)'):
    """
    Illustrate a Type I improper integral by shading area for increasing upper limits.

    Parameters
    ----------
    t_vals : list of float -- sequence of upper limits tending to infinity
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    b_max = max(t_vals)
    xs = np.linspace(a, b_max, 800)
    ax.plot(xs, [f(x) for x in xs], 'k-', linewidth=2, label=label)

    colors = plt.cm.Blues(np.linspace(0.3, 0.85, len(t_vals)))
    for t, col in zip(t_vals, colors):
        xt = np.linspace(a, t, 300)
        area = float(np.trapz([f(x) for x in xt], xt))
        ax.fill_between(xt, 0, [f(x) for x in xt], alpha=0.35, color=col,
                        label=f't={t}: area ≈ {area:.4f}')

    ax.axhline(0, color='k', linewidth=0.5)
    ax.set_xlabel('x', fontsize=12)
    ax.set_title(f'Improper integral: $\\int_{{{a}}}^{{\\infty}} f(x)\\,dx$',
                 fontsize=12, fontweight='bold')
    ax.legend(fontsize=9, loc='upper right')
    ax.grid(True, alpha=0.3)

    if created:
        return fig, ax

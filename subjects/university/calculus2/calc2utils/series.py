"""
series.py -- Sequences, series, convergence tests, power series, and Taylor/Maclaurin polynomials.
"""

import numpy as np
import matplotlib.pyplot as plt
import sympy as sp


# ---------------------------------------------------------------------------
# Sequences
# ---------------------------------------------------------------------------

def sequence_terms(a_n, n_max=20):
    """
    Compute the first n_max terms of a sequence.

    Parameters
    ----------
    a_n : callable -- function of n (integer)
    n_max : int

    Returns (ns, terms) as numpy arrays.
    """
    ns = np.arange(1, n_max + 1)
    terms = np.array([float(a_n(n)) for n in ns])
    return ns, terms


def draw_sequence(a_n, n_max=20, limit=None, ax=None, figsize=(10, 5),
                  label='a_n'):
    """
    Plot a sequence as a stem plot with optional limit line.
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    ns, terms = sequence_terms(a_n, n_max)
    ax.stem(ns, terms, linefmt='#2980b9', markerfmt='o', basefmt='k-',
            label=label)

    if limit is not None:
        ax.axhline(limit, color='#e74c3c', linestyle='--', linewidth=1.5,
                   label=f'L = {limit}')

    ax.set_xlabel('n', fontsize=12)
    ax.set_ylabel('a_n', fontsize=12)
    ax.set_title('Sequence', fontsize=12, fontweight='bold')
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)

    if created:
        return fig, ax


def draw_partial_sums(a_n, n_max=30, true_sum=None, ax=None, figsize=(10, 5),
                      label='S_n'):
    """
    Plot partial sums S_n = sum_{k=1}^{n} a_k with optional convergence line.
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    ns, terms = sequence_terms(a_n, n_max)
    partial = np.cumsum(terms)

    ax.plot(ns, partial, 'o-', color='#2980b9', linewidth=1.5, markersize=4, label=label)

    if true_sum is not None:
        ax.axhline(true_sum, color='#e74c3c', linestyle='--', linewidth=1.5,
                   label=f'S = {true_sum}')

    ax.set_xlabel('n', fontsize=12)
    ax.set_ylabel('S_n', fontsize=12)
    ax.set_title('Partial Sums', fontsize=12, fontweight='bold')
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)

    if created:
        return fig, ax
    return partial


# ---------------------------------------------------------------------------
# Geometric and p-series
# ---------------------------------------------------------------------------

def geometric_series_sum(a, r, n_terms):
    """
    Return (partial_sum, exact_sum_if_converges) for geometric series a * r^k, k=0..inf.
    """
    partial = a * (1 - r**n_terms) / (1 - r) if r != 1 else a * n_terms
    exact = a / (1 - r) if abs(r) < 1 else None
    return float(partial), exact


def p_series_partial(p, n_max):
    """Return partial sum of p-series sum 1/n^p up to n_max."""
    ns = np.arange(1, n_max + 1, dtype=float)
    return float(np.sum(1 / ns**p))


# ---------------------------------------------------------------------------
# Convergence tests (symbolic / numeric)
# ---------------------------------------------------------------------------

def ratio_test(a_n_expr, n_sym=None):
    """
    Apply the Ratio Test symbolically.

    Parameters
    ----------
    a_n_expr : sympy expression in n
    n_sym : sympy Symbol (default n)

    Returns (L, conclusion) where L is the limit and conclusion is a string.
    """
    if n_sym is None:
        n_sym = sp.Symbol('n', positive=True)
    n = n_sym
    ratio = sp.simplify(a_n_expr.subs(n, n + 1) / a_n_expr)
    L = sp.limit(sp.Abs(ratio), n, sp.oo)
    L_simplified = sp.simplify(L)
    if L_simplified < 1:
        conclusion = 'CONVERGES (L < 1)'
    elif L_simplified > 1:
        conclusion = 'DIVERGES (L > 1)'
    else:
        conclusion = 'INCONCLUSIVE (L = 1)'
    return L_simplified, conclusion


def root_test(a_n_expr, n_sym=None):
    """
    Apply the Root Test symbolically.

    Returns (L, conclusion).
    """
    if n_sym is None:
        n_sym = sp.Symbol('n', positive=True)
    n = n_sym
    L = sp.limit(sp.Abs(a_n_expr) ** (sp.Rational(1, 1) / n), n, sp.oo)
    L_simplified = sp.simplify(L)
    if L_simplified < 1:
        conclusion = 'CONVERGES (L < 1)'
    elif L_simplified > 1:
        conclusion = 'DIVERGES (L > 1)'
    else:
        conclusion = 'INCONCLUSIVE (L = 1)'
    return L_simplified, conclusion


def integral_test_check(f, a=1, b=10000, n=50000):
    """
    Numerically estimate whether sum converges via integral test.

    If integral(f, a, inf) is finite => converges. Returns (integral_value, converges).
    """
    xs = np.linspace(a, b, n)
    ys = np.array([f(x) for x in xs])
    val = float(np.trapz(ys, xs))
    return val, np.isfinite(val) and val < 1e12


def alternating_series_check(b_n, n_max=50):
    """
    Check Alternating Series Test conditions numerically:
    1. b_n is decreasing
    2. lim b_n = 0

    Returns (is_decreasing, limit_is_zero, error_bound_at_n_max).
    """
    ns = np.arange(1, n_max + 1)
    bs = np.array([float(b_n(n)) for n in ns])
    is_decreasing = bool(np.all(np.diff(bs) <= 0))
    limit_is_zero = bool(abs(bs[-1]) < 1e-6)
    error_bound = float(bs[n_max - 1]) if n_max <= len(bs) else float(bs[-1])
    return is_decreasing, limit_is_zero, error_bound


# ---------------------------------------------------------------------------
# Power series and radius of convergence
# ---------------------------------------------------------------------------

def radius_of_convergence(c_n_expr, n_sym=None):
    """
    Find radius of convergence R = 1/L where L = lim |c_{n+1}/c_n|.

    Parameters
    ----------
    c_n_expr : sympy expression for the coefficient c_n

    Returns (R, L).
    """
    if n_sym is None:
        n_sym = sp.Symbol('n', positive=True)
    n = n_sym
    ratio = sp.Abs(c_n_expr.subs(n, n + 1) / c_n_expr)
    L = sp.limit(ratio, n, sp.oo)
    L = sp.simplify(L)
    if L == 0:
        R = sp.oo
    elif L == sp.oo:
        R = sp.Integer(0)
    else:
        R = sp.simplify(1 / L)
    return R, L


def draw_power_series_convergence(c_n, x_vals, n_terms=20, true_fn=None,
                                   ax=None, figsize=(10, 5)):
    """
    Plot partial sums of power series sum c_n * x^n for several x values.

    Parameters
    ----------
    c_n : callable -- coefficient function c_n(n)
    x_vals : list of float -- x values to evaluate at
    true_fn : callable -- the known closed-form sum (if available)
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    ns = np.arange(0, n_terms)
    colors = plt.cm.viridis(np.linspace(0, 0.85, len(x_vals)))

    for x, col in zip(x_vals, colors):
        terms = np.array([c_n(n) * x**n for n in ns])
        partial = np.cumsum(terms)
        ax.plot(ns, partial, 'o-', color=col, linewidth=1.5, markersize=3,
                label=f'x = {x}')
        if true_fn is not None:
            ax.axhline(true_fn(x), color=col, linestyle='--', linewidth=1, alpha=0.6)

    ax.set_xlabel('n (terms included)', fontsize=12)
    ax.set_ylabel('Partial sum', fontsize=12)
    ax.set_title('Power Series Partial Sums', fontsize=12, fontweight='bold')
    ax.legend(fontsize=10, loc='best')
    ax.grid(True, alpha=0.3)

    if created:
        return fig, ax


# ---------------------------------------------------------------------------
# Taylor / Maclaurin polynomials
# ---------------------------------------------------------------------------

def taylor_polynomial(f_expr, x0, degree, var=None):
    """
    Compute the Taylor polynomial of f at x = x0 up to given degree.

    Parameters
    ----------
    f_expr : sympy expression
    x0 : float or sympy expression -- center
    degree : int

    Returns (poly_expr, coefficients list, steps list)
    """
    if var is None:
        var = sp.Symbol('x')
    x = var
    poly = sp.Integer(0)
    coeffs = []
    steps = []
    for k in range(degree + 1):
        dk = sp.diff(f_expr, x, k).subs(x, x0)
        fac = sp.factorial(k)
        ck = sp.simplify(dk / fac)
        coeffs.append(ck)
        term = ck * (x - x0)**k
        poly += term
        steps.append(
            f"k={k}: f^({k})({x0}) = {sp.latex(dk)},  "
            f"c_{k} = {sp.latex(ck)},  "
            f"term = {sp.latex(sp.simplify(term))}"
        )
    return sp.expand(poly), coeffs, steps


def draw_taylor_approximations(f, f_expr, x0, degrees, x_range, var=None,
                                ax=None, figsize=(10, 6)):
    """
    Draw f(x) alongside several Taylor polynomial approximations.

    Parameters
    ----------
    f : callable (numpy-compatible) -- for plotting the true function
    f_expr : sympy expression -- for computing Taylor polynomials
    x0 : float -- center of expansion
    degrees : list of int -- polynomial degrees to show
    x_range : (a, b) -- plot range
    """
    if var is None:
        var = sp.Symbol('x')

    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    a, b = x_range
    xs = np.linspace(a, b, 500)

    try:
        ys = f(xs)
    except Exception:
        ys = np.array([float(f_expr.subs(var, xi)) for xi in xs])

    ax.plot(xs, ys, 'k-', linewidth=2.5, label='f(x)', zorder=5)

    colors = plt.cm.plasma(np.linspace(0.1, 0.85, len(degrees)))
    y_lim_vals = [ys]

    for deg, col in zip(degrees, colors):
        poly, _, _ = taylor_polynomial(f_expr, x0, deg, var)
        poly_fn = sp.lambdify(var, poly, 'numpy')
        try:
            py = poly_fn(xs)
        except Exception:
            py = np.array([float(poly.subs(var, xi)) for xi in xs])
        # Clip extreme values for cleaner plot
        py_clipped = np.clip(py, -10 * np.max(np.abs(ys)) - 10,
                              10 * np.max(np.abs(ys)) + 10)
        ax.plot(xs, py_clipped, '--', color=col, linewidth=1.5,
                label=f'T_{deg}(x)', zorder=3)
        y_lim_vals.append(py_clipped)

    ax.axvline(x0, color='#7f8c8d', linestyle=':', linewidth=1, alpha=0.7,
               label=f'x = {x0} (center)')

    # Set reasonable y limits
    all_y = np.concatenate([arr for arr in y_lim_vals if np.isfinite(arr).any()])
    finite = all_y[np.isfinite(all_y)]
    if len(finite):
        margin = 0.1 * (finite.max() - finite.min() + 0.1)
        ax.set_ylim(finite.min() - margin, finite.max() + margin)

    ax.set_xlabel('x', fontsize=12)
    ax.set_ylabel('y', fontsize=12)
    ax.set_title(f'Taylor Polynomials centered at x = {x0}',
                 fontsize=12, fontweight='bold')
    ax.legend(fontsize=10, loc='best')
    ax.grid(True, alpha=0.3)

    if created:
        return fig, ax


def draw_taylor_error(f, f_expr, x0, degrees, x_range, var=None,
                       ax=None, figsize=(10, 5)):
    """
    Plot the absolute error |f(x) - T_n(x)| for several degrees.
    """
    if var is None:
        var = sp.Symbol('x')

    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    a, b = x_range
    xs = np.linspace(a, b, 400)
    try:
        ys = f(xs)
    except Exception:
        ys = np.array([float(f_expr.subs(var, xi)) for xi in xs])

    colors = plt.cm.plasma(np.linspace(0.1, 0.85, len(degrees)))
    for deg, col in zip(degrees, colors):
        poly, _, _ = taylor_polynomial(f_expr, x0, deg, var)
        poly_fn = sp.lambdify(var, poly, 'numpy')
        try:
            py = poly_fn(xs)
        except Exception:
            py = np.array([float(poly.subs(var, xi)) for xi in xs])
        err = np.abs(ys - py)
        ax.semilogy(xs, np.clip(err, 1e-16, None), color=col, linewidth=1.5,
                    label=f'|f - T_{deg}|')

    ax.set_xlabel('x', fontsize=12)
    ax.set_ylabel('Absolute Error', fontsize=12)
    ax.set_title(f'Taylor Polynomial Error (center x = {x0})',
                 fontsize=12, fontweight='bold')
    ax.legend(fontsize=10)
    ax.grid(True, which='both', alpha=0.3)

    if created:
        return fig, ax

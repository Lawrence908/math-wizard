"""
integration.py -- Riemann sums, FTC, substitution visualizations.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches


def draw_riemann_sum(f, a, b, n, method='right', ax=None, figsize=(10, 5),
                     f_label='f(x)', color='#3498db', alpha=0.5):
    """
    Draw a Riemann sum approximation for integral of f over [a, b].

    Parameters
    ----------
    f : callable
    a, b : float -- integration limits
    n : int -- number of subintervals
    method : 'left' | 'right' | 'mid'
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    xs = np.linspace(a, b, 500)
    ax.plot(xs, f(xs), 'k-', linewidth=2, label=f_label)

    dx = (b - a) / n
    x_left = np.linspace(a, b - dx, n)

    if method == 'left':
        x_sample = x_left
        label = f'Left Riemann sum (n={n})'
    elif method == 'right':
        x_sample = x_left + dx
        label = f'Right Riemann sum (n={n})'
    else:
        x_sample = x_left + dx / 2
        label = f'Midpoint Riemann sum (n={n})'

    total = 0.0
    for xi in x_sample:
        yi = f(xi)
        rect = patches.Rectangle(
            (xi - dx / 2 if method == 'mid' else (xi if method == 'right' else xi),
             min(yi, 0)),
            dx if method != 'mid' else dx,
            abs(yi),
            linewidth=0.8, edgecolor='#2c3e50', facecolor=color, alpha=alpha
        )
        # Simpler approach: just draw from x_left edge
        x0 = xi - dx if method == 'right' else xi if method == 'left' else xi - dx / 2
        rect2 = patches.Rectangle(
            (x0, min(yi, 0)), dx, abs(yi),
            linewidth=0.8, edgecolor='#2c3e50', facecolor=color, alpha=alpha
        )
        ax.add_patch(rect2)
        total += yi * dx

    ax.axhline(0, color='k', linewidth=0.5)
    ax.set_xlim(a - 0.1 * (b - a), b + 0.1 * (b - a))
    y_vals = f(xs)
    pad = 0.15 * (y_vals.max() - y_vals.min() + 0.1)
    ax.set_ylim(y_vals.min() - pad, y_vals.max() + pad)
    ax.set_xlabel('x', fontsize=12)
    ax.set_ylabel('f(x)', fontsize=12)
    ax.set_title(f'{label}  |  Approx = {total:.4f}', fontsize=12, fontweight='bold')
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)

    if created:
        return fig, ax
    return total


def riemann_sum_value(f, a, b, n, method='right'):
    """Return the numeric value of the Riemann sum."""
    dx = (b - a) / n
    x_left = np.linspace(a, b - dx, n)
    if method == 'left':
        xs = x_left
    elif method == 'right':
        xs = x_left + dx
    else:
        xs = x_left + dx / 2
    return float(np.sum(f(xs) * dx))


def draw_riemann_convergence(f, a, b, exact, ns=None, ax=None, figsize=(9, 5)):
    """
    Plot Riemann sum approximation error vs n to show convergence to exact value.

    Parameters
    ----------
    exact : float -- the true value of the integral
    ns : list of int -- subinterval counts to test
    """
    if ns is None:
        ns = [2, 5, 10, 20, 50, 100, 200, 500]
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    for method, color, marker in [('left', '#e74c3c', 'o'), ('right', '#3498db', 's'),
                                   ('mid', '#27ae60', '^')]:
        errors = [abs(riemann_sum_value(f, a, b, n, method) - exact) for n in ns]
        ax.loglog(ns, errors, color=color, marker=marker, label=f'{method.capitalize()} sum',
                  linewidth=1.5, markersize=5)

    ax.set_xlabel('Number of subintervals (n)', fontsize=12)
    ax.set_ylabel('|Approximation - Exact|', fontsize=12)
    ax.set_title('Riemann Sum Convergence', fontsize=12, fontweight='bold')
    ax.legend(fontsize=11)
    ax.grid(True, which='both', alpha=0.3)

    if created:
        return fig, ax


def draw_ftc_accumulation(f, a, x_vals, ax=None, figsize=(10, 5)):
    """
    Draw F(x) = integral from a to x of f(t) dt for several x_vals,
    shading the accumulated area.

    Parameters
    ----------
    x_vals : list of float -- x values to illustrate accumulation at
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    b = max(x_vals)
    ts = np.linspace(a, b + 0.5, 500)
    ax.plot(ts, f(ts), 'k-', linewidth=2, label='f(t)')

    colors = plt.cm.Blues(np.linspace(0.3, 0.8, len(x_vals)))
    for xv, col in zip(x_vals, colors):
        tx = np.linspace(a, xv, 300)
        ax.fill_between(tx, 0, f(tx), alpha=0.4, color=col,
                        label=f'F({xv:.1f}) = {float(np.trapz(f(tx), tx)):.3f}')
        ax.axvline(xv, color=col, linestyle='--', linewidth=1)

    ax.axhline(0, color='k', linewidth=0.5)
    ax.set_xlabel('t', fontsize=12)
    ax.set_ylabel('f(t)', fontsize=12)
    ax.set_title(f'FTC Part 2: $F(x) = \\int_{{{a}}}^x f(t)\\,dt$',
                 fontsize=12, fontweight='bold')
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)

    if created:
        return fig, ax


def draw_net_change(v, t_range, ax=None, figsize=(10, 5)):
    """
    Draw a velocity function and shade positive/negative areas separately,
    illustrating displacement vs distance.
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    ts = np.linspace(*t_range, 500)
    vs = v(ts)
    ax.plot(ts, vs, 'k-', linewidth=2, label='v(t)')
    ax.fill_between(ts, 0, vs, where=(vs >= 0), alpha=0.4, color='#27ae60',
                    label='Positive area (forward)')
    ax.fill_between(ts, 0, vs, where=(vs < 0), alpha=0.4, color='#e74c3c',
                    label='Negative area (backward)')
    ax.axhline(0, color='k', linewidth=0.8)

    displacement = float(np.trapz(vs, ts))
    distance = float(np.trapz(np.abs(vs), ts))

    ax.set_xlabel('t', fontsize=12)
    ax.set_ylabel('v(t)', fontsize=12)
    ax.set_title(
        f'Net change (displacement) = {displacement:.3f}  |  '
        f'Total distance = {distance:.3f}',
        fontsize=11, fontweight='bold'
    )
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)

    if created:
        return fig, ax

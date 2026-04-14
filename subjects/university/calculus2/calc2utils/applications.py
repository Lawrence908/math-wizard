"""
applications.py -- Area between curves, volumes of revolution (disk/washer/shell),
                   arc length, and hydrostatic force.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import sympy as sp


# ---------------------------------------------------------------------------
# Area between curves
# ---------------------------------------------------------------------------

def area_between_curves(f, g, a, b, n=1000):
    """
    Compute the area between f and g over [a, b] numerically.

    Returns (area, x_arr, f_arr, g_arr)
    """
    xs = np.linspace(a, b, n)
    fs = np.array([f(x) for x in xs])
    gs = np.array([g(x) for x in xs])
    area = float(np.trapz(np.abs(fs - gs), xs))
    return area, xs, fs, gs


def draw_area_between_curves(f, g, a, b, ax=None, figsize=(10, 5),
                              f_label='f(x)', g_label='g(x)', n=500):
    """
    Draw two curves and shade the area between them.

    Returns (fig, ax) or area value depending on whether ax was provided.
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    xs = np.linspace(a, b, n)
    fs = np.array([f(x) for x in xs])
    gs = np.array([g(x) for x in xs])

    ax.plot(xs, fs, '#2980b9', linewidth=2, label=f_label)
    ax.plot(xs, gs, '#e74c3c', linewidth=2, label=g_label)

    # Shade where f > g and g > f separately
    ax.fill_between(xs, fs, gs, where=(fs >= gs), alpha=0.35, color='#3498db',
                    label='f(x) > g(x)')
    ax.fill_between(xs, fs, gs, where=(fs < gs), alpha=0.35, color='#e74c3c',
                    label='g(x) > f(x)')

    area = float(np.trapz(np.abs(fs - gs), xs))
    ax.set_title(f'Area between curves = {area:.5f}', fontsize=12, fontweight='bold')
    ax.set_xlabel('x', fontsize=12)
    ax.axhline(0, color='k', linewidth=0.5)
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)

    if created:
        return fig, ax
    return area


def find_intersections(f, g, a, b, n=2000):
    """
    Find approximate x-values where f(x) = g(x) on [a, b] by sign changes.

    Returns list of floats.
    """
    xs = np.linspace(a, b, n)
    diff = np.array([f(x) - g(x) for x in xs])
    crossings = []
    for i in range(len(diff) - 1):
        if diff[i] * diff[i + 1] < 0:
            # Linear interpolation
            xi = xs[i] - diff[i] * (xs[i + 1] - xs[i]) / (diff[i + 1] - diff[i])
            crossings.append(float(xi))
    return crossings


# ---------------------------------------------------------------------------
# Volumes of revolution
# ---------------------------------------------------------------------------

def volume_disk_washer(f, g, a, b, axis='x', n=1000):
    """
    Compute volume using disk (g=0) or washer method revolving around x-axis.

    Parameters
    ----------
    f : outer function (radius from axis)
    g : inner function (hole radius), pass lambda x: 0 for solid disk
    axis : 'x' only (revolving around x-axis)

    Returns float volume.
    """
    xs = np.linspace(a, b, n)
    outer = np.array([f(x) for x in xs])
    inner = np.array([g(x) for x in xs])
    integrand = np.pi * (outer**2 - inner**2)
    return float(np.trapz(integrand, xs))


def volume_shell(f, a, b, n=1000):
    """
    Compute volume using shell method revolving around y-axis.

    V = 2*pi * integral(x * f(x), a, b)
    """
    xs = np.linspace(a, b, n)
    fs = np.array([f(x) for x in xs])
    integrand = 2 * np.pi * xs * fs
    return float(np.trapz(integrand, xs))


def draw_washer_cross_section(f, g, a, b, n_washers=8, ax=None, figsize=(10, 5),
                               f_label='f(x) outer', g_label='g(x) inner'):
    """
    Draw the 2D profile showing washer cross-sections.
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    xs = np.linspace(a, b, 500)
    fs = np.array([f(x) for x in xs])
    gs = np.array([g(x) for x in xs])

    ax.plot(xs, fs, '#2980b9', linewidth=2, label=f_label)
    ax.plot(xs, -fs, '#2980b9', linewidth=2, linestyle='--', alpha=0.5)
    ax.plot(xs, gs, '#e74c3c', linewidth=2, label=g_label)
    ax.plot(xs, -gs, '#e74c3c', linewidth=2, linestyle='--', alpha=0.5)

    ax.fill_between(xs, gs, fs, alpha=0.25, color='#3498db')
    ax.fill_between(xs, -fs, -gs, alpha=0.25, color='#3498db')

    # Draw a few representative washers
    x_washers = np.linspace(a + (b - a) / (2 * n_washers),
                            b - (b - a) / (2 * n_washers), n_washers)
    for xw in x_washers:
        R = f(xw)
        r = g(xw)
        theta = np.linspace(0, 2 * np.pi, 60)
        ax.plot([xw] * 2, [r, R], color='#7f8c8d', linewidth=1.5, alpha=0.6)
        ax.plot([xw] * 2, [-r, -R], color='#7f8c8d', linewidth=1.5, alpha=0.6)

    vol = volume_disk_washer(f, g, a, b)
    ax.axhline(0, color='k', linewidth=1)
    ax.set_xlabel('x', fontsize=12)
    ax.set_title(f'Washer Method  |  V = {vol:.5f}', fontsize=12, fontweight='bold')
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)

    if created:
        return fig, ax
    return vol


def draw_shell_profile(f, a, b, n_shells=6, ax=None, figsize=(10, 5),
                        f_label='f(x)'):
    """
    Draw the 2D profile showing cylindrical shells.
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    xs = np.linspace(a, b, 500)
    fs = np.array([f(x) for x in xs])

    ax.plot(xs, fs, 'k-', linewidth=2, label=f_label)
    ax.fill_between(xs, 0, fs, alpha=0.15, color='#9b59b6')

    # Draw representative shells
    dx = (b - a) / n_shells
    colors = plt.cm.Purples(np.linspace(0.4, 0.85, n_shells))
    for i, col in enumerate(colors):
        xi = a + i * dx + dx / 2
        hi = f(xi)
        rect = patches.Rectangle((xi - dx / 2, 0), dx, hi,
                                   facecolor=col, alpha=0.5,
                                   edgecolor='#6c3483', linewidth=1)
        ax.add_patch(rect)
        ax.annotate(f'r={xi:.2f}', (xi, hi / 2), ha='center', fontsize=7,
                    color='#6c3483')

    vol = volume_shell(f, a, b)
    ax.axhline(0, color='k', linewidth=0.5)
    ax.set_xlabel('x', fontsize=12)
    ax.set_ylabel('f(x)', fontsize=12)
    ax.set_title(f'Shell Method  |  V = {vol:.5f}', fontsize=12, fontweight='bold')
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)

    if created:
        return fig, ax
    return vol


# ---------------------------------------------------------------------------
# Arc length
# ---------------------------------------------------------------------------

def arc_length(f, a, b, n=2000):
    """
    Compute arc length of y = f(x) over [a, b] numerically.

    L = integral sqrt(1 + (f'(x))^2) dx
    """
    xs = np.linspace(a, b, n)
    # Numerical derivative
    ys = np.array([f(x) for x in xs])
    dydx = np.gradient(ys, xs)
    integrand = np.sqrt(1 + dydx**2)
    return float(np.trapz(integrand, xs))


def arc_length_sympy(f_expr, a, b, var=None):
    """
    Compute arc length symbolically using SymPy.

    Parameters
    ----------
    f_expr : sympy expression
    a, b : integration limits (numeric or sympy)
    var : sympy Symbol (default x)

    Returns (length_expr, steps)
    """
    if var is None:
        var = sp.Symbol('x')
    df = sp.diff(f_expr, var)
    integrand = sp.sqrt(1 + df**2)
    length = sp.integrate(integrand, (var, a, b))
    steps = [
        f"f(x) = {sp.latex(f_expr)}",
        f"f'(x) = {sp.latex(df)}",
        f"L = \\int_{{{a}}}^{{{b}}} \\sqrt{{1 + [f'(x)]^2}}\\,dx",
        f"  = \\int_{{{a}}}^{{{b}}} \\sqrt{{1 + ({sp.latex(df)})^2}}\\,dx",
        f"  = \\int_{{{a}}}^{{{b}}} {sp.latex(integrand)}\\,dx",
        f"  = {sp.latex(sp.simplify(length))}",
    ]
    return length, steps


def draw_arc_length(f, a, b, ax=None, figsize=(10, 5), f_label='f(x)'):
    """
    Draw f(x) with the arc highlighted and annotated with arc length.
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    xs = np.linspace(a - 0.2, b + 0.2, 600)
    xs_arc = np.linspace(a, b, 500)
    fs_arc = np.array([f(x) for x in xs_arc])

    ax.plot(xs, [f(x) for x in xs], 'k--', linewidth=1.5, alpha=0.4, label=f_label)
    ax.plot(xs_arc, fs_arc, '#e74c3c', linewidth=3, label='Arc')

    L = arc_length(f, a, b)
    ax.set_title(f'Arc Length L = {L:.5f}', fontsize=12, fontweight='bold')
    ax.set_xlabel('x', fontsize=12)
    ax.axhline(0, color='k', linewidth=0.5)
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)

    if created:
        return fig, ax
    return L


# ---------------------------------------------------------------------------
# Hydrostatic force
# ---------------------------------------------------------------------------

def hydrostatic_force(width_fn, depth_fn, h_start, h_end, rho=1000, g=9.81, n=1000):
    """
    Compute hydrostatic force on a vertical plate.

    F = rho * g * integral(depth(h) * width(h), h_start, h_end)

    Parameters
    ----------
    width_fn : callable -- width of plate at depth h
    depth_fn : callable -- depth of water at position h (usually = h if measured from surface)
    h_start, h_end : float -- integration limits (h = 0 at surface)
    rho : float -- fluid density kg/m^3 (water = 1000)
    g : float -- gravitational acceleration m/s^2

    Returns float force in Newtons.
    """
    hs = np.linspace(h_start, h_end, n)
    integrand = np.array([depth_fn(h) * width_fn(h) for h in hs])
    return rho * g * float(np.trapz(integrand, hs))


def draw_hydrostatic_plate(width_fn, h_start, h_end, surface_depth=0,
                            ax=None, figsize=(8, 6), rho=1000, g=9.81):
    """
    Draw the submerged plate with pressure gradient shading.
    """
    created = ax is None
    if created:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        fig = ax.get_figure()

    hs = np.linspace(h_start, h_end, 200)
    ws = np.array([width_fn(h) for h in hs])

    # Shade the plate with pressure color gradient
    for i in range(len(hs) - 1):
        h_mid = (hs[i] + hs[i + 1]) / 2
        w_mid = (ws[i] + ws[i + 1]) / 2
        pressure = rho * g * h_mid
        color_val = min(1.0, pressure / (rho * g * h_end))
        rect = patches.Rectangle((-w_mid / 2, -hs[i + 1]),
                                   w_mid, hs[i + 1] - hs[i],
                                   facecolor=plt.cm.Blues(0.3 + 0.5 * color_val),
                                   edgecolor='none')
        ax.add_patch(rect)

    ax.plot(-ws / 2, -hs, 'k-', linewidth=2)
    ax.plot(ws / 2, -hs, 'k-', linewidth=2)
    ax.axhline(0, color='#3498db', linewidth=2, linestyle='-', label='Water surface')

    F = hydrostatic_force(width_fn, lambda h: h, h_start, h_end, rho, g)
    ax.set_ylabel('Depth (m, positive downward)', fontsize=11)
    ax.set_title(f'Hydrostatic Force F = {F:,.1f} N', fontsize=12, fontweight='bold')
    ax.set_ylim(-(h_end + 0.2), 0.5)
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f'{-y:.1f}'))

    if created:
        return fig, ax
    return F

"""Secondary math (grades 8-12) utilities for Math Wizard.

This package provides visualization and interaction helpers for secondary-level
math topics: equations, exponents, polynomials, functions, systems, trigonometry,
and more.

Modules
-------
- algebra.py     : equations, exponent laws, polynomials, factoring, algebra tiles
- functions.py   : linear functions, slope, systems of equations, graphing
- trigonometry.py: right triangles, SOH-CAH-TOA, special angles, unit circle
"""

__version__ = "0.2.0"

from . import algebra, functions, trigonometry  # noqa: F401

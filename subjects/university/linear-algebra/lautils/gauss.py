"""Step-by-step Gaussian elimination engine using exact (sympy) arithmetic."""

import numpy as np
import sympy
from IPython.display import display, HTML


class GaussianSolver:
    """
    Step-by-step Gaussian elimination with exact rational arithmetic.

    Parameters
    ----------
    augmented_matrix : array-like
        The augmented matrix [A | b]. Can be numpy array or nested list.
    """

    def __init__(self, augmented_matrix):
        M = np.asarray(augmented_matrix, dtype=float)
        self.original = M.copy()
        self.rows, self.cols = M.shape
        # Convert to sympy Rational for exact fractions
        self.matrix = sympy.Matrix(M.tolist()).applyfunc(
            lambda x: sympy.Rational(x).limit_denominator(1000)
        )
        self.steps = []
        self.descriptions = []
        self._record("Start", None)

    def _record(self, desc, pivot_pos):
        """Record the current state as a step."""
        self.steps.append(self.matrix.copy())
        self.descriptions.append(desc)

    def _swap_rows(self, i, j):
        """Swap rows i and j."""
        self.matrix.row_swap(i, j)
        self._record(f"R{i+1} <-> R{j+1}", None)

    def _scale_row(self, i, scalar):
        """Multiply row i by scalar."""
        self.matrix.row_op(i, lambda val, col: scalar * val)
        if scalar == 1:
            return
        self._record(f"({scalar}) * R{i+1} -> R{i+1}", None)

    def _add_rows(self, target, source, scalar):
        """Add scalar * row[source] to row[target]."""
        self.matrix.row_op(
            target, lambda val, col: val + scalar * self.matrix[source, col]
        )
        if scalar == 0:
            return
        sign = "+" if scalar > 0 else "-"
        abs_scalar = abs(scalar)
        if abs_scalar == 1:
            scalar_str = ""
        else:
            scalar_str = f"{abs_scalar}"
        self._record(
            f"R{target+1} {sign} {scalar_str}R{source+1} -> R{target+1}",
            None,
        )

    def row_echelon(self):
        """Reduce to row echelon form (REF), recording each step."""
        M = self.matrix
        rows, cols = M.shape
        pivot_row = 0

        for col in range(cols):
            if pivot_row >= rows:
                break

            # Find pivot in this column
            pivot = None
            for r in range(pivot_row, rows):
                if M[r, col] != 0:
                    pivot = r
                    break

            if pivot is None:
                continue

            # Swap if needed
            if pivot != pivot_row:
                self._swap_rows(pivot_row, pivot)

            # Scale pivot to 1
            pivot_val = M[pivot_row, col]
            if pivot_val != 1:
                self._scale_row(pivot_row, sympy.Rational(1, pivot_val))

            # Eliminate below
            for r in range(pivot_row + 1, rows):
                if M[r, col] != 0:
                    factor = -M[r, col]
                    self._add_rows(r, pivot_row, factor)

            pivot_row += 1

        return self

    def reduced_row_echelon(self):
        """Reduce to reduced row echelon form (RREF), recording each step."""
        # First get to REF
        self.row_echelon()

        M = self.matrix
        rows, cols = M.shape

        # Now eliminate above each pivot (back substitution)
        # Find pivot positions
        pivots = []
        for r in range(rows):
            for c in range(cols):
                if M[r, c] == 1:
                    # Check it's a leading 1
                    is_pivot = all(M[r, k] == 0 for k in range(c))
                    if is_pivot:
                        pivots.append((r, c))
                        break

        # Eliminate above each pivot, from bottom to top
        for r, c in reversed(pivots):
            for target in range(r):
                if M[target, c] != 0:
                    factor = -M[target, c]
                    self._add_rows(target, r, factor)

        return self

    def get_steps(self):
        """Return list of (description, matrix_as_numpy) tuples."""
        result = []
        for desc, mat in zip(self.descriptions, self.steps):
            # Convert sympy matrix to float numpy array
            arr = np.array(mat.tolist(), dtype=float)
            result.append((desc, arr))
        return result

    def get_solution(self, n_vars=None):
        """
        Extract the solution from the RREF augmented matrix.

        Parameters
        ----------
        n_vars : int, optional
            Number of variables. If None, assumes cols - 1.

        Returns
        -------
        dict with keys:
            'type': 'unique', 'infinite', or 'inconsistent'
            'solution': the solution vector (for unique) or parametric description
            'pivot_cols': list of pivot column indices
            'free_cols': list of free variable column indices
        """
        M = self.matrix
        rows, cols = M.shape
        if n_vars is None:
            n_vars = cols - 1

        # Find pivot columns
        pivot_cols = []
        for r in range(rows):
            for c in range(n_vars):
                if M[r, c] == 1 and all(M[k, c] == 0 for k in range(rows) if k != r):
                    pivot_cols.append(c)
                    break

        free_cols = [c for c in range(n_vars) if c not in pivot_cols]

        # Check for inconsistency: a row like [0 0 ... 0 | b] with b != 0
        for r in range(rows):
            if all(M[r, c] == 0 for c in range(n_vars)) and M[r, n_vars] != 0:
                return {
                    'type': 'inconsistent',
                    'solution': None,
                    'pivot_cols': pivot_cols,
                    'free_cols': free_cols,
                }

        if len(free_cols) == 0:
            # Unique solution
            sol = np.zeros(n_vars)
            for i, pc in enumerate(pivot_cols):
                sol[pc] = float(M[i, n_vars])
            return {
                'type': 'unique',
                'solution': sol,
                'pivot_cols': pivot_cols,
                'free_cols': free_cols,
            }
        else:
            return {
                'type': 'infinite',
                'solution': 'Infinitely many solutions (free variables present)',
                'pivot_cols': pivot_cols,
                'free_cols': free_cols,
            }


def display_step(matrix, description, divider_col=None, pivot_positions=None):
    """
    Display a single Gaussian elimination step as formatted HTML.

    Parameters
    ----------
    matrix : ndarray
        The current matrix state.
    description : str
        Description of the row operation.
    divider_col : int, optional
        Column index for augmented matrix divider.
    """
    M = np.asarray(matrix)
    rows, cols = M.shape

    html = f'<div style="margin:8px 0;">'
    html += f'<div style="font-weight:bold; color:#1565C0; margin-bottom:4px;">{description}</div>'
    html += '<table style="display:inline-block; border-left:2px solid black; border-right:2px solid black; border-spacing:0px 4px;">'

    for i in range(rows):
        html += "<tr>"
        for j in range(cols):
            border = ""
            if divider_col is not None and j == divider_col:
                border = "border-left:2px solid black; "

            val = M[i, j]
            # Format as fraction if close to a simple fraction
            frac = sympy.Rational(val).limit_denominator(100)
            if abs(float(frac) - val) < 1e-10:
                if frac.q == 1:
                    val_str = str(int(frac.p))
                else:
                    val_str = f"{frac.p}/{frac.q}"
            else:
                val_str = f"{val:.3f}"

            html += f'<td style="text-align:right; padding:2px 10px; {border}">{val_str}</td>'
        html += "</tr>"

    html += "</table></div>"
    display(HTML(html))


def solve_and_display(augmented_matrix, divider_col=None, mode="rref"):
    """
    Convenience function: solve a system and display all steps.

    Parameters
    ----------
    augmented_matrix : array-like
    divider_col : int, optional
        Column index for the augmented divider. If None, uses last column.
    mode : str
        'ref' for row echelon form, 'rref' for reduced row echelon form.

    Returns
    -------
    solver : GaussianSolver
    """
    solver = GaussianSolver(augmented_matrix)

    if divider_col is None:
        divider_col = np.asarray(augmented_matrix).shape[1] - 1

    if mode == "rref":
        solver.reduced_row_echelon()
    else:
        solver.row_echelon()

    steps = solver.get_steps()
    for desc, mat in steps:
        display_step(mat, desc, divider_col)

    return solver

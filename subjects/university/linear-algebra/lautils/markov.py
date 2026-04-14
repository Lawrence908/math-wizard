"""Markov chain and population growth (Leslie model) simulation utilities."""

import numpy as np
import matplotlib.pyplot as plt


class MarkovChain:
    """
    Markov chain simulator with visualization.

    Parameters
    ----------
    transition_matrix : array-like
        Column-stochastic matrix P where P[i,j] = probability of
        transitioning from state j to state i.
    state_labels : list of str, optional
        Names for each state.
    """

    def __init__(self, transition_matrix, state_labels=None):
        self.P = np.asarray(transition_matrix, dtype=float)
        n = self.P.shape[0]
        self.state_labels = state_labels or [f"S{i+1}" for i in range(n)]

        # Validate column-stochastic
        col_sums = self.P.sum(axis=0)
        if not np.allclose(col_sums, 1.0):
            print(f"Warning: columns sum to {col_sums}, not 1. "
                  "Transition matrix should be column-stochastic.")

    def simulate(self, initial_state, n_steps):
        """
        Simulate the Markov chain for n_steps.

        Parameters
        ----------
        initial_state : array-like
            Initial state vector (should sum to total population or 1).
        n_steps : int

        Returns
        -------
        history : ndarray of shape (n_steps + 1, n_states)
        """
        x = np.asarray(initial_state, dtype=float)
        history = [x.copy()]
        for _ in range(n_steps):
            x = self.P @ x
            history.append(x.copy())
        return np.array(history)

    def find_steady_state(self):
        """
        Compute the steady state vector by solving (P - I)x = 0
        with the constraint that entries sum to 1.

        Returns
        -------
        steady : ndarray
        """
        n = self.P.shape[0]
        # Solve (P - I)x = 0 with sum(x) = 1
        A = self.P - np.eye(n)
        # Replace last equation with sum = 1
        A[-1, :] = 1
        b = np.zeros(n)
        b[-1] = 1
        steady = np.linalg.solve(A, b)
        return steady

    def plot_evolution(self, initial_state, n_steps, figsize=(10, 5)):
        """Plot state probabilities/populations over time."""
        history = self.simulate(initial_state, n_steps)
        fig, ax = plt.subplots(figsize=figsize)

        for i, label in enumerate(self.state_labels):
            ax.plot(range(n_steps + 1), history[:, i], "o-",
                    label=label, linewidth=2, markersize=4)

        # Steady state lines
        try:
            steady = self.find_steady_state()
            total = np.sum(initial_state)
            for i, label in enumerate(self.state_labels):
                ax.axhline(y=steady[i] * total, color=f"C{i}",
                           linestyle="--", alpha=0.5)
        except np.linalg.LinAlgError:
            pass

        ax.set_xlabel("Time Step", fontsize=12)
        ax.set_ylabel("Population / Probability", fontsize=12)
        ax.set_title("Markov Chain Evolution", fontsize=14)
        ax.legend(fontsize=11)
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        return fig, ax

    def plot_state_diagram(self, figsize=(6, 6)):
        """Draw a simple state transition diagram."""
        n = self.P.shape[0]
        fig, ax = plt.subplots(figsize=figsize)
        ax.set_xlim(-2, 2)
        ax.set_ylim(-2, 2)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title("State Transition Diagram", fontsize=14)

        # Position states in a circle
        angles = np.linspace(0, 2 * np.pi, n, endpoint=False) - np.pi / 2
        positions = np.array([[np.cos(a), np.sin(a)] for a in angles]) * 1.2

        # Draw states
        for i, (pos, label) in enumerate(zip(positions, self.state_labels)):
            circle = plt.Circle(pos, 0.25, fill=True, color="#2196F3",
                                alpha=0.3, linewidth=2, edgecolor="#2196F3")
            ax.add_patch(circle)
            ax.text(pos[0], pos[1], label, ha="center", va="center",
                    fontsize=13, fontweight="bold")

        # Draw transitions
        for i in range(n):
            for j in range(n):
                prob = self.P[i, j]
                if prob < 0.01:
                    continue
                if i == j:
                    # Self-loop
                    angle = angles[i]
                    loop_center = positions[i] + 0.4 * np.array(
                        [np.cos(angle), np.sin(angle)])
                    ax.annotate(
                        f"{prob:.2f}", xy=loop_center, fontsize=9,
                        ha="center", va="center",
                        bbox=dict(boxstyle="round,pad=0.2", fc="white",
                                  ec="gray", alpha=0.8))
                else:
                    start = positions[j]
                    end = positions[i]
                    direction = end - start
                    dist = np.linalg.norm(direction)
                    direction /= dist
                    # Shorten arrows to not overlap circles
                    start_adj = start + direction * 0.3
                    end_adj = end - direction * 0.3
                    # Offset for bidirectional arrows
                    perp = np.array([-direction[1], direction[0]]) * 0.05
                    ax.annotate(
                        "", xy=end_adj + perp, xytext=start_adj + perp,
                        arrowprops=dict(arrowstyle="->,head_width=0.15",
                                        color="#333", lw=1.5))
                    mid = (start_adj + end_adj) / 2 + perp * 3
                    ax.text(mid[0], mid[1], f"{prob:.2f}", fontsize=9,
                            ha="center", va="center",
                            bbox=dict(boxstyle="round,pad=0.1", fc="white",
                                      ec="gray", alpha=0.8))

        fig.tight_layout()
        return fig, ax

    def power_convergence(self, max_power=20):
        """Compute P^k for increasing k, return list of matrices."""
        powers = [self.P.copy()]
        Pk = self.P.copy()
        for _ in range(max_power - 1):
            Pk = Pk @ self.P
            powers.append(Pk.copy())
        return powers


class LeslieModel:
    """
    Leslie population growth model.

    Parameters
    ----------
    leslie_matrix : array-like
        Leslie matrix L where first row = fecundities, subdiagonal = survival rates.
    age_labels : list of str, optional
    """

    def __init__(self, leslie_matrix, age_labels=None):
        self.L = np.asarray(leslie_matrix, dtype=float)
        n = self.L.shape[0]
        self.age_labels = age_labels or [f"Age {i}" for i in range(n)]

    def simulate(self, initial_population, n_generations):
        """Simulate population over generations."""
        x = np.asarray(initial_population, dtype=float)
        history = [x.copy()]
        for _ in range(n_generations):
            x = self.L @ x
            history.append(x.copy())
        return np.array(history)

    def plot_evolution(self, initial_population, n_generations, figsize=(10, 5)):
        """Plot population by age group over generations."""
        history = self.simulate(initial_population, n_generations)
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize)

        # By age group
        for i, label in enumerate(self.age_labels):
            ax1.plot(range(n_generations + 1), history[:, i], "o-",
                     label=label, linewidth=2, markersize=4)
        ax1.set_xlabel("Generation", fontsize=12)
        ax1.set_ylabel("Population", fontsize=12)
        ax1.set_title("Population by Age Group", fontsize=13)
        ax1.legend(fontsize=10)
        ax1.grid(True, alpha=0.3)

        # Total population
        totals = history.sum(axis=1)
        ax2.plot(range(n_generations + 1), totals, "o-", color="#F44336",
                 linewidth=2, markersize=4)
        ax2.set_xlabel("Generation", fontsize=12)
        ax2.set_ylabel("Total Population", fontsize=12)
        ax2.set_title("Total Population", fontsize=13)
        ax2.grid(True, alpha=0.3)

        fig.tight_layout()
        return fig, (ax1, ax2)

    def growth_rate(self):
        """Compute the dominant eigenvalue (long-term growth rate)."""
        eigenvalues = np.linalg.eigvals(self.L)
        return np.max(np.abs(eigenvalues))

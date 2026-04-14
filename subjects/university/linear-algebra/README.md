# Interactive Linear Algebra

*By Chris Lawrence*

A collection of **16 interactive Jupyter notebooks** covering a full introductory linear algebra course. Each notebook pairs with a lecture section and provides hands-on visualizations, interactive widgets, and practice problems using Python.

Built as a study companion and teaching aid -- every concept comes with sliders, plots, and step-by-step tools you can manipulate to build intuition.

**No install required** -- every notebook has an "Open in Colab" button to run directly in your browser.

## What's Inside

### Chapter 1: Vectors
| Notebook | Colab | Topics |
|----------|-------|--------|
| **1.1** Geometry & Algebra of Vectors | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch1_vectors/1_1_geometry_algebra_of_vectors.ipynb) | Vector addition (parallelogram rule), scalar multiplication, linear combinations |
| **1.2** Length and Angle: The Dot Product | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch1_vectors/1_2_length_angle_dot_product.ipynb) | Dot product, angle visualization, orthogonality explorer, projection decomposition |
| **1.3** Lines and Planes | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch1_vectors/1_3_lines_and_planes.ipynb) | Normal & parametric forms, 3D rotatable planes, line/plane intersections |

### Chapter 2: Systems of Linear Equations
| Notebook | Colab | Topics |
|----------|-------|--------|
| **2.1** Introduction to Systems | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch2_systems/2_1_intro_to_systems.ipynb) | Equation classifier, 2D line intersections, 3D plane geometry |
| **2.2** Gaussian Elimination | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch2_systems/2_2_gaussian_elimination.ipynb) | Interactive row operations, step-by-step solver with exact fractions, practice mode |
| **2.3** Spanning Sets & Linear Independence | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch2_systems/2_3_spanning_sets_linear_independence.ipynb) | Span visualizer (R^2/R^3), independence tester, geometric interpretations |
| **2.4** Applications | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch2_systems/2_4_applications.ipynb) | Network flow diagrams with interactive free variables, electrical circuits |

### Chapter 3: Matrices
| Notebook | Colab | Topics |
|----------|-------|--------|
| **3.1** Matrix Operations | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch3_matrices/3_1_matrix_operations.ipynb) | Matrix anatomy, addition, matrix-vector product (row & column views), multiplication |
| **3.2** Matrix Algebra | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch3_matrices/3_2_matrix_algebra.ipynb) | AB vs BA explorer, matrix powers, special matrices gallery |
| **3.3** The Inverse of a Matrix | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch3_matrices/3_3_inverse_of_a_matrix.ipynb) | 2x2 formula, row reduction stepper, determinant & invertibility link |
| **3.5** Subspaces, Basis, Dimension & Rank | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch3_matrices/3_5_subspaces_basis_dimension_rank.ipynb) | Column/null space visualizer, basis finder, rank-nullity theorem |
| **3.6** Linear Transformations | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch3_matrices/3_6_linear_transformations.ipynb) | Animated grid deformations, transformation gallery, shape transforms, composition |
| **3.7** Applications | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch3_matrices/3_7_applications_markov_population.ipynb) | Markov chain simulator, steady state convergence, Leslie population model |

### Chapter 4: Eigenvalues and Eigenvectors
| Notebook | Colab | Topics |
|----------|-------|--------|
| **4.1** Eigenvalues & Eigenvectors | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch4_eigen/4_1_eigenvalues_eigenvectors.ipynb) | Eigenvector hunter, eigenspace overlay on grid transformations |
| **4.2** Determinants | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch4_eigen/4_2_determinants.ipynb) | Parallelogram area, 3D parallelepiped volume, cofactor expansion, characteristic polynomial |
| **4.3** Eigenvalues of n x n Matrices | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/linear-algebra/blob/main/notebooks/ch4_eigen/4_3_eigen_nxn_matrices.ipynb) | Characteristic polynomial (symbolic), algebraic vs geometric multiplicity, diagonalization |

## Highlights

- **Animated grid transformations** -- watch the 2D plane smoothly deform under matrix multiplication
- **Gaussian elimination stepper** -- walk through row reduction with exact fractions, one step at a time
- **Eigenvector hunter** -- drag a vector around and find the directions that only stretch, never rotate
- **Markov chain simulator** -- step through time and watch convergence to steady state
- **3D rotatable plots** -- planes, subspaces, and parallelepipeds you can spin with the mouse
- **Practice problems** -- self-check quizzes with instant feedback in every notebook

## Getting Started

### Option 1: Google Colab (no install)

Click any "Open in Colab" badge in the table above. The first cell automatically clones the repo and installs dependencies. Nothing to install on your machine.

> **Note:** Some interactive widgets (ipympl sliders) have limited support in Colab. For the full interactive experience, run locally with JupyterLab.

### Option 2: Run Locally (full experience)

**Prerequisites:** Python 3.10+ and pip.

### Setup

```bash
# Clone the repository
git clone https://github.com/Lawrence908/linear-algebra.git
cd linear-algebra

# Create a virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Launch JupyterLab
jupyter lab notebooks/
```

Or use the one-line setup script:

```bash
./setup.sh
```

### Quick Start

1. Run `jupyter lab notebooks/` to open the notebook browser
2. Navigate into any chapter folder (e.g., `ch3_matrices/`)
3. Open a notebook and run all cells (Shift+Enter through each, or Run > Run All Cells)
4. Interact with the sliders, buttons, and input widgets

### Requirements

The notebooks use these Python libraries (all installed via `requirements.txt`):

- **numpy** -- numerical computation
- **matplotlib** + **ipympl** -- interactive 2D/3D plots
- **ipywidgets** -- sliders, buttons, dropdowns
- **sympy** -- exact symbolic computation (fractions in Gaussian elimination)
- **plotly** -- interactive 3D visualizations
- **scipy** -- additional linear algebra routines

## Project Structure

```
linear-algebra/
├── lectures/           # Course lecture PDFs (by chapter/section)
├── lautils/            # Shared Python utilities
│   ├── plotting.py     # Vector, grid, and matrix display helpers
│   ├── transforms.py   # Matrix transformation & animation engine
│   ├── gauss.py        # Step-by-step Gaussian elimination (exact fractions)
│   ├── markov.py       # Markov chain & Leslie model simulation
│   └── widgets.py      # Reusable interactive widget components
├── notebooks/
│   ├── ch1_vectors/    # 3 notebooks
│   ├── ch2_systems/    # 4 notebooks
│   ├── ch3_matrices/   # 6 notebooks
│   └── ch4_eigen/      # 3 notebooks
├── requirements.txt
└── setup.sh
```

## Tips for Students

- **Start anywhere** -- each notebook is self-contained. Jump to the chapter you're studying.
- **Experiment** -- change the matrix entries, move the sliders, try edge cases. Breaking things is learning.
- **Read the markdown cells** -- they explain the concepts before each interactive section.
- **Try the practice problems** -- they're at the end of each notebook with instant feedback.
- **Use the "Try it yourself" prompts** -- these are open-ended cells where you can write your own code.

## Tips for Instructors

- Notebooks can be used as **live demos** during lectures -- the interactive widgets work well on a projector.
- Each notebook maps to a **single lecture section**, so you can assign them alongside your existing slides.
- The `lautils/` package can be extended with additional visualization functions.
- Notebooks export to static HTML via `jupyter nbconvert --to html <notebook>.ipynb` for students without Python.

## Textbook

These notebooks follow the structure and notation of:

> **Linear Algebra: A Modern Introduction, 4th Edition**
> by David Poole (Cengage Learning, 2015)
> ISBN: 978-1285463247

Available through most university libraries and bookstores.

## Acknowledgments

Created by Chris Lawrence with AI assistance using [Claude Code](https://claude.ai/claude-code) as an interactive study tool for an introductory linear algebra course.

## License

MIT License -- see [LICENSE](LICENSE) for details.

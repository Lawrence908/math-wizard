# Interactive Linear Algebra: Project Overview

## The Problem

Linear algebra is one of the most visual branches of mathematics -- vectors are arrows, matrices transform space, determinants measure area -- but most courses teach it with static slides and textbook figures. Students memorize formulas for Gaussian elimination or eigenvalue computation without ever seeing what a matrix *does* to the plane, or why an eigenvector is special.

I was taking an introductory linear algebra course using David Poole's *Linear Algebra: A Modern Introduction* and found myself constantly wanting to *move* the vectors, *adjust* the matrix entries, and *watch* the transformation happen. So I built it.

## What I Built

**16 interactive Jupyter notebooks** covering a full linear algebra course (Chapters 1-4), plus a shared Python utility package (`lautils`) that powers the visualizations. Every notebook maps 1:1 to a lecture section and provides:

- **Interactive widgets** -- sliders, buttons, and input fields that let you manipulate vectors, matrices, and parameters in real time
- **Rich visualizations** -- 2D and 3D plots that update live as you change inputs
- **Step-by-step algorithm tools** -- Gaussian elimination with exact fractions, one row operation at a time
- **Practice problems** -- self-check quizzes with instant feedback

The notebooks are designed to work as both a self-study tool and a teaching aid for live lecture demos.

### Signature Features

**Animated Grid Transformations (Section 3.6)**
The centerpiece of the project. A 2x2 matrix defines a linear transformation, and you watch the entire coordinate grid smoothly deform from the identity to that matrix. Four sliders let you adjust the matrix entries in real time. A dropdown gallery provides named transformations (rotation, reflection, shear, scaling, projection) with the matrix and grid shown side by side. You can also apply transformations to shapes -- the letter "F" is particularly effective because its asymmetry makes rotations and reflections unambiguous.

**Eigenvector Hunter (Section 4.1)**
Most vectors change direction when multiplied by a matrix. Eigenvectors are the rare ones that only get scaled. This widget lets you drag a vector around the plane and see both the original vector and its image under the matrix. When you find a direction where the image is parallel to the original -- the display lights up green and reports the eigenvalue. It makes the abstract definition Ax = lambda*x feel tangible.

**Gaussian Elimination Stepper (Section 2.2)**
Enter an augmented matrix and step through row reduction with Previous/Next buttons. Each step shows the row operation in standard notation (R2 - 3R1 -> R2) and the resulting matrix with exact fractions (using SymPy's rational arithmetic, matching the textbook's presentation). There's also a practice mode that generates random systems and checks your work.

**Markov Chain Simulator (Section 3.7)**
Enter a transition matrix, set an initial state, and click "Next Step" to watch the population/probability vector evolve over time. A convergence plot shows the state probabilities approaching the steady state. The steady state is computed by solving Px = x and displayed alongside the simulated limit.

## Technical Architecture

### Utility Package (`lautils/`)

Rather than duplicating plotting code across 16 notebooks, I built a shared Python package with five modules:

- **`plotting.py`** -- Vector drawing, grid rendering, matrix display (HTML-formatted with bracket notation), parallelogram/eigenspace visualization. Every plotting function returns matplotlib figure objects for composability.
- **`transforms.py`** -- Matrix transformation engine: grid deformation, shape transformation, smooth animation (interpolating from I to A over configurable frames), named transformation gallery, composition visualization.
- **`gauss.py`** -- Step-by-step Gaussian elimination using SymPy Rational arithmetic for exact fractions. Records every row operation as a labeled step, supports both REF and RREF, and classifies solutions (unique/infinite/inconsistent).
- **`markov.py`** -- MarkovChain class (simulation, convergence plotting, state diagrams, steady-state computation) and LeslieModel class (population growth by age group, dominant eigenvalue as growth rate).
- **`widgets.py`** -- Reusable ipywidgets components: matrix input grids, vector sliders, step-through navigation, self-check quiz widgets.

This separation means the visualization logic is testable, maintainable, and reusable across all notebooks -- and it makes the project extensible to other frontends (Streamlit, Voila, Jupyter Book) without rewriting the core code.

### Notebook Design

Each notebook follows a consistent structure:
1. Setup cell (imports, matplotlib widget backend, Colab auto-detection)
2. Concept sections: markdown explanation followed by interactive visualization
3. "Try it yourself" prompts for open-ended exploration
4. Practice problems with instant feedback
5. Summary with connections to other sections

The notebooks use `%matplotlib widget` (ipympl) for interactive pan/zoom on plots, ipywidgets for controls, and Plotly for 3D visualizations that support mouse rotation.

### Google Colab Support

Every notebook includes an "Open in Colab" badge and auto-detection code that clones the repository and installs dependencies when running in Colab. This makes the notebooks accessible to anyone with a browser -- no local Python installation required.

## Topics Covered

| Chapter | Notebooks | Sections |
|---------|-----------|----------|
| **1. Vectors** | 3 | Geometry & algebra, dot product & projections, lines & planes (2D/3D) |
| **2. Systems of Linear Equations** | 4 | System geometry, Gaussian elimination, spanning sets & independence, network flow applications |
| **3. Matrices** | 6 | Operations, algebra, inverses, subspaces/basis/rank, linear transformations, Markov chains |
| **4. Eigenvalues & Eigenvectors** | 3 | Eigenvalue/eigenvector intuition, determinants (area/volume), n x n characteristic polynomials |

## Tech Stack

- **Python 3.10+** -- core language
- **NumPy** -- matrix and vector computation
- **Matplotlib + ipympl** -- interactive 2D/3D plotting with widget backend
- **ipywidgets** -- sliders, buttons, dropdowns, interactive controls
- **SymPy** -- symbolic computation, exact fraction arithmetic
- **Plotly** -- 3D interactive plots (planes, subspaces, parallelepipeds)
- **SciPy** -- supplementary linear algebra routines
- **JupyterLab** -- primary notebook environment

## What I Learned

Building this project reinforced the linear algebra concepts themselves -- you don't really understand eigenvalues until you've written the code that finds them and the visualization that shows why they matter. But it also exercised:

- **Software architecture** -- designing a utility package that 16 notebooks share without duplication
- **Scientific visualization** -- making matplotlib interactive with ipympl and ipywidgets, managing figure lifecycles, animating transformations
- **Symbolic computation** -- using SymPy for exact arithmetic that matches textbook notation
- **Educational design** -- structuring interactive content so the interactivity serves the learning, not the other way around

## Links

- **Repository**: [github.com/Lawrence908/linear-algebra](https://github.com/Lawrence908/linear-algebra)
- **Textbook**: *Linear Algebra: A Modern Introduction, 4th Edition* by David Poole

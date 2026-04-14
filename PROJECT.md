# Math Wizard: Project Overview

## The Problem

Most math software falls into one of two traps: it either drills rote procedures (flash cards, timed tests, answer-checking) or it dumps static explanations and expects students to make the conceptual leap on their own. Neither approach gives students the one thing that actually builds intuition: the ability to *experiment*.

A child learning fractions needs to see the pizza slice shrink as the denominator grows. A grade 9 student discovering exponents needs to watch the graph steepen as the power increases. A university student learning linear algebra needs to grab a matrix entry with a slider and watch the entire coordinate grid deform in real time. Static images and passive video cannot do this. A worksheet definitely cannot.

I started building this platform while taking an introductory linear algebra course, frustrated that the visual, spatial nature of the subject was completely absent from the course materials. After building 16 interactive notebooks for that course, I realized the same problem existed at every level of math education, all the way down to a grade 3 student trying to understand what multiplication actually means. So I kept building.

## What I Built

**135 interactive Jupyter notebooks** spanning grade 3 through university, organized into five subject levels. Each notebook pairs a conceptual explanation with live, manipulable visualizations and a set of self-check practice problems.

The project is structured as a **multi-package Python monorepo**: a shared core library (`mathcore`) handles plotting primitives, quiz widgets, color palettes, and Google Colab compatibility, while each subject level ships its own utility package (`elemutils`, `secutils`, `lautils`) with the specialized tools its notebooks need.

Every notebook runs in Google Colab without installation. A first-cell setup routine detects Colab, clones the repository, and installs the required packages automatically. Students need only a browser.

### Elementary (Grades 3-7, 67 notebooks)

The elementary notebooks are built around one constraint: a child should be able to use them with light parent support. Text is short. Visuals are large and colorful. Every interactive element is a simple slider or button with a clearly labeled range. Multiple-choice quizzes give instant, encouraging feedback.

The conceptual coverage follows the British Columbia K-7 curriculum: multiplication as repeated groups and arrays (with dot-grid visualizations), long division with step-by-step remainders, fraction comparison using bar and pizza-slice models, decimal place value on animated number lines, integer operations on a bidirectional number line with arrows, ratio tables, percent bars, area and perimeter of 2D shapes, volume of rectangular prisms, coordinate plane graphing, and an introduction to patterns and variables.

The `elemutils` package provides the arithmetic engine and visual components these notebooks share: exact fraction arithmetic, configurable number lines and grid-paper axes, ratio and percentage bar widgets, and a geometry module for area and perimeter calculations.

### Secondary (Grades 8-12, 30 notebooks)

The secondary notebooks shift to a more academic tone while keeping interactivity at the center. The visualizations become more mathematical: function plotters with adjustable parameters, dynamic graphs that respond to coefficient sliders, and step-by-step symbolic solvers.

Coverage spans the BC grades 8-12 curriculum. Grade 8-9 notebooks cover square roots and the Pythagorean theorem (with a visual proof), surface area and volume of 3D solids, linear equations and inequalities, rational numbers, and an introduction to polynomials. Grades 10-12 extend into the function-centric curriculum: linear, quadratic, exponential, logarithmic, and trigonometric functions, all with sliders that manipulate transformations in real time. The grade 12 notebooks also cover permutations and combinations with a visual counting argument.

The `secutils` package handles the underlying math: polynomial evaluation and factoring helpers, function transformation logic, trigonometric utilities, combinatorics formulas, and a sequences module for arithmetic and geometric series.

### University: Calculus 2 (13 notebooks)

The calculus 2 notebooks cover second-semester calculus with live plots that update as parameters change. Riemann sum animations show convergence to the definite integral as partition count increases. Volume-of-revolution notebooks animate the disk and shell methods in 3D. Taylor polynomial notebooks overlay successive approximations on the target function so students can see the polynomial converging.

Coverage: definite integrals and the Fundamental Theorem, u-substitution, integration by parts, trigonometric substitution, partial fractions, numerical methods (midpoint, trapezoid, Simpson), improper integrals, area between curves, volumes of revolution, arc length, separable ODEs, sequences and series, convergence tests (integral, comparison, alternating, ratio, root), power series, and Taylor/Maclaurin series.

The `calc2utils` package provides the underlying machinery: numerical and symbolic integration helpers, convergence test implementations, application formulas (arc length, volume by shells), and series visualization tools.

### University: Discrete Mathematics (9 notebooks)

The discrete math notebooks use NetworkX for live graph rendering and animated counting arguments for combinatorics. Hasse diagram notebooks let students add and remove edges and watch the poset properties update. Graph colouring notebooks run a greedy algorithm step by step and show the resulting chromatic number.

Coverage spans two parts. Part A (combinatorics): the multiplication principle and permutations, relations and equivalence classes, combinatorial proof techniques, binomial coefficients and multisets (stars-and-bars), inclusion-exclusion and the pigeonhole principle. Part B (graph theory): graph fundamentals and subgraphs, connectivity and spanning trees with BFS/DFS visualization, graph colouring and planar graphs, and partially ordered sets with Hasse diagrams.

The `discreteutils` package provides combinatorics utilities (counting formulas, partition and equivalence class tools), a relations module (property checking, quotient set computation), and a graphs module built on NetworkX (isomorphism checking, colouring algorithms, planarity testing, Hasse diagram rendering).

### University: Linear Algebra (16 notebooks)

The linear algebra notebooks are the origin of the project and its most technically developed section. They map 1:1 to chapters 1-4 of Poole's *Linear Algebra: A Modern Introduction, 4th Edition* and are designed to work as both self-study tools and live lecture demonstrations.

Four signature features define this level:

**Animated Grid Transformations (3.6):** A 2x2 matrix definition smoothly deforms the entire coordinate grid from the identity to that matrix. Four sliders adjust entries in real time. A gallery of named transformations (rotation, shear, reflection, projection) lets students see the geometric meaning of each. Shapes, including an asymmetric letter "F", can be passed through the transformation to make rotations and reflections unambiguous.

**Eigenvector Hunter (4.1):** A draggable vector traces the plane while its image under the matrix is drawn alongside. When the vector lands on an eigenspace direction, the display lights up and reports the eigenvalue. The abstract definition Ax = lambda*x becomes something you can feel.

**Gaussian Elimination Stepper (2.2):** An augmented matrix is reduced one row operation at a time. Each step labels the operation in standard notation and shows the resulting matrix with exact fractions via SymPy rational arithmetic, matching textbook presentation. A practice mode generates random systems for the student to reduce.

**Markov Chain Simulator (3.7):** A transition matrix and initial state vector step forward in discrete time. A convergence plot tracks the state vector approaching the steady state, which is computed analytically by solving Px = x and displayed alongside the simulation.

The `lautils` package provides the shared machinery: matrix and vector plotting, a grid-deformation and animation engine, step-by-step Gaussian elimination with exact arithmetic, a Markov chain class with steady-state computation, and a Leslie population model.

## Technical Architecture

### The Core Package (`mathcore`)

Every notebook in the project imports `mathcore` for three things:

- **Colab compatibility** (`notebook.py`): `colab_setup()` is the first call in every notebook. In Colab it clones the repository and pip-installs the required packages; locally it is a no-op. This single function is what makes every notebook environment-agnostic.
- **Shared plotting** (`plotting.py`): Number lines, grid-paper axes, 2D coordinate systems, region shading, and large-text number and equation displays used by elementary and secondary notebooks.
- **Shared widgets** (`widgets.py`): A multiple-choice quiz widget and a numerical answer checker with encouraging feedback, used at every level.
- **Visual style** (`styles.py`): Two palettes, `KID_COLORS` (bright, high-contrast, for elementary) and `ACADEMIC_COLORS` (muted, professional, for secondary and university), plus `apply_kid_theme()` for larger fonts and rounded elements.

### Subject Packages

Each subject level ships as its own pip-installable package under `subjects/<level>/`:

- `elemutils`: Arithmetic operations, fraction and decimal utilities, integer and ratio logic, geometry primitives, basic statistics, algebraic patterns, and a simple games module for elementary drill activities.
- `secutils`: Algebra and polynomial helpers, function transformation logic, trigonometric tools, combinatorics, sequences, and a statistics module for secondary-level data analysis.
- `lautils`: Matrix and vector plotting, transformation and animation engine, step-by-step Gaussian elimination (SymPy-exact), Markov chain and Leslie model simulation, and reusable widget components for matrix input and step navigation.
- `calc2utils`: Numerical and symbolic integration helpers, convergence test implementations, application formulas (arc length, volumes of revolution), and series visualization tools.
- `discreteutils`: Combinatorics utilities (counting formulas, partition and equivalence class tools), a relations module (property checking, quotient sets), and a graphs module built on NetworkX (colouring algorithms, planarity testing, Hasse diagram rendering).

Installing a subject package (`pip install -e subjects/elementary`) makes its top-level module importable from anywhere in the notebook tree without `sys.path` manipulation.

### Colab Compatibility

Supporting Google Colab without a separate hosted version required solving one concrete problem: in Colab, the repository does not exist on disk and no packages are installed. The `colab_setup()` function in `mathcore.notebook` detects the Colab runtime via an environment check, clones the repository to `/content/`, and runs `pip install` on `mathcore` and the relevant subject package. The entire setup runs in the first cell and takes under 30 seconds. Every subsequent cell imports normally.

Interactive widget support differs between environments. `ipywidgets` works in both. `ipympl` (the `%matplotlib widget` backend) gives richer interactivity locally but has limited support in Colab. Notebooks choose the backend based on what the feature requires: the linear algebra transformation animations use `widget` mode and note the Colab limitation; most other notebooks default to `inline` so Colab users are never broken.

## Tech Stack

- **Python 3.10+**
- **NumPy** -- matrix and vector computation
- **Matplotlib + ipympl** -- interactive 2D/3D plotting with widget backend
- **ipywidgets** -- sliders, buttons, dropdowns, quiz controls
- **SymPy** -- exact symbolic computation (Gaussian elimination, characteristic polynomials)
- **Plotly** -- 3D interactive visualizations (planes, subspaces, parallelepipeds)
- **SciPy** -- supplementary linear algebra routines
- **NetworkX** -- graph construction and algorithm library (discrete math)
- **JupyterLab** -- primary notebook environment

## What I Learned

Building a 113-notebook curriculum across 10+ years of mathematical content exercised a different set of skills than any single project would.

**Software architecture at scale.** Designing a shared core that 113 notebooks import, plus three subject-specific packages, forced real decisions about what belongs in a shared library versus what stays local. The rule that emerged: anything used by more than one notebook in the same subject goes in the subject package; anything used across subjects goes in `mathcore`. This kept the packages focused and avoided the trap of a single bloated utility module.

**Educational design.** The technical challenge is not building the widget. It is figuring out what the widget should do. The eigenvector hunter went through several designs before arriving at the drag-and-watch interaction that makes the concept click. The Gaussian elimination stepper was nearly replaced with a full solver before realizing that the student value is in the individual steps, not the answer. Every visualization had to earn its place by making something clearer than text alone could.

**Cross-environment compatibility.** Supporting local JupyterLab and Google Colab from the same notebook file required understanding the differences in rendering, package availability, and widget support between the two environments, and writing the Colab detection and setup logic that bridges them transparently.

**Curriculum thinking.** Spanning grade 3 through university means holding 13+ years of mathematical progression in your head at once and thinking about how concepts scaffold onto each other. The fraction notebooks in grade 3 are building the intuition that the linear algebra notebooks will rely on in a completely different form 15 years later.

## Links

- **Repository**: [github.com/Lawrence908/math-wizard](https://github.com/Lawrence908/math-wizard)
- **Linear Algebra Textbook**: *Linear Algebra: A Modern Introduction, 4th Edition* by David Poole (Cengage Learning, 2015)
- **Curriculum Reference**: British Columbia Ministry of Education mathematics curriculum, K-12

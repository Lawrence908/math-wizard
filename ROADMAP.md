# Roadmap

This file tracks planned additions to Math Wizard. Items are roughly priority-ordered within each section. Completed items move to the changelog at the bottom.

Community contributions are welcome on any item marked **open**. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to get started.

---

## University courses

### Calculus 1 (open)

The most significant gap in the university section. Calc 2 exists but has no prerequisite. A Calc 1 course would cover:

- Limits and continuity (epsilon-delta visually, limit laws, one-sided limits)
- The derivative (limit definition, tangent line animation, derivative rules)
- Derivative applications (curve sketching, optimization, related rates, linearization)
- Introduction to integration (antiderivatives, Riemann sums, basic FTC)

Package: new `calc1utils` under `subjects/university/calculus1/`. Should share the integration animation approach with `calc2utils`.

### Probability and Statistics (open)

Natural extension of the discrete math combinatorics section and the secondary data strand. A university intro stats course would cover:

- Descriptive statistics and data visualization (histograms, box plots, normal distribution)
- Probability (sample spaces, conditional probability, Bayes' theorem)
- Discrete distributions (binomial, geometric, Poisson)
- Continuous distributions (uniform, normal, exponential)
- Inference (confidence intervals, hypothesis testing)

Package: new `statsutils` under `subjects/university/stats/`. NetworkX already in place for graph visualizations; scipy.stats provides the distribution machinery.

---

## Content gaps (existing subjects)

### Secondary statistics (open)

`secutils/statistics.py` exists but only grade 8 probability is covered in notebooks. The BC secondary curriculum has data analysis content in grades 9-12:

- Grade 9: scatter plots, line of best fit, interpolation/extrapolation
- Grade 10: two-variable statistics, correlation coefficient
- Grade 11: normal distribution, z-scores, standard deviation
- Grade 12: statistical inference, confidence intervals (intro)

These can be added as additional notebooks in the existing secondary grade folders.

### Grade 6.6: Two-Step Equations (open)

The notebook path is defined in CURRICULUM.md but the file does not exist:
`subjects/elementary/notebooks/grade6_algebra/6_6_two_step_equations.ipynb`

Covers: solving ax + b = c with balance-scale visualization, checking solutions.

### Grade 3 data (open)

BC grade 3 covers pictographs and bar graphs. A notebook at:
`subjects/elementary/notebooks/grade3_data/3_9_bar_graphs_pictographs.ipynb`

### Grade 4 measurement (open)

Elapsed time, unit conversion (cm/m/km, g/kg, mL/L). A notebook at:
`subjects/elementary/notebooks/grade4_measurement/4_8_measurement_time.ipynb`

### Grade 11 absolute value (open)

Absolute value functions and equations are core BC Pre-Calc 11 content. Missing entirely from the secondary section.

### Grade 12 reciprocal and absolute value functions (open)

BC Pre-Calc 12 includes reciprocal functions (1/f(x) graphing) and absolute value functions. Missing.

---

## Infrastructure

### Jupyter Book deployment (open)

Compile all notebooks into a searchable static website deployable to GitHub Pages. This gives the project a real URL and makes it accessible to non-technical users without needing to understand GitHub or Colab.

Steps:
1. Add `jupyter-book` to dev dependencies.
2. Write `_config.yml` and `_toc.yml` at the repo root.
3. Set up GitHub Actions workflow: `jupyter-book build` on push to `main`, deploy to `gh-pages` branch.

### Subject-level READMEs (open)

`subjects/elementary/` and `subjects/secondary/` have no README. First-time visitors landing on those directories from GitHub see nothing. Add `README.md` for each with: a brief description, a full notebook table with Colab badges, and local setup instructions.

### Binder support (open)

Add `binder/environment.yml` to enable mybinder.org launch badges. Binder supports ipympl widgets better than Colab, making it a better option for the linear algebra animation notebooks.

### GIF assets for README (in progress)

Generate short animated GIFs of the most visually striking interactions for the main README:
- Grid transformation animation (rotation, shear)
- Taylor polynomial convergence
- Eigenvector hunter

Script: `scripts/make_gifs.py`.

---

## Changelog

### 2026-04

- Added Calculus 2 subject (`calc2utils`, 13 notebooks, 4 sections)
- Added Discrete Mathematics subject (`discreteutils`, 9 notebooks, 2 parts)
- Added `PROJECT.md` narrative overview
- Rewrote main `README.md` with full notebook tables and Colab badges for all 135 notebooks
- Added `CONTRIBUTING.md`, `ROADMAP.md`, and GitHub issue templates

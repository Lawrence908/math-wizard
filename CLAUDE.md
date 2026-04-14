# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Writing Style

- Do not use em dashes (—) in docs, markdown cells, or any user-facing text. Use commas, parentheses, colons, or separate sentences instead.
- Go light on emojis. Avoid decorative or playful ones; only use professional, functional emojis (e.g. a checkmark or warning icon) when they add real information.

## Project Overview

Math Wizard is an interactive Jupyter notebook platform for learning math from grade 3 through university. Notebooks pair visual/interactive widgets (matplotlib + ipywidgets) with practice problems. Every notebook must be runnable in **both** local JupyterLab and **Google Colab** without modification.

## Setup & Common Commands

```bash
./setup.sh                       # create .venv, install mathcore + all subject packages in editable mode
source .venv/bin/activate
jupyter lab                      # primary dev environment
```

Install a single subject package manually:
```bash
pip install -e .                              # mathcore (root)
pip install -e subjects/elementary            # elemutils
pip install -e subjects/university/linear-algebra   # lautils
```

There is no lint/test tooling wired up at the repo root. `subjects/university/linear-algebra/tests/` exists but is currently empty.

## Architecture

The repo is a **multi-package monorepo** of pip-installable Python packages, one shared core + one per subject area:

- `mathcore/` — root package (`pyproject.toml` at repo root). Shared utilities imported by every subject: `plotting.py`, `widgets.py`, `styles.py`, and `notebook.py` (Colab detection + setup).
- `subjects/<level>/<subject>/` — each subject is its own installable package with its own `pyproject.toml` and top-level module name:
  - `subjects/elementary/` → package `elemutils` (arithmetic, fractions, decimals, integers, ratios, percentages, algebra, geometry, patterns, games)
  - `subjects/university/linear-algebra/` → package `lautils` (transforms, gauss, markov, plotting, widgets)
- `subjects/<level>/<subject>/notebooks/` — the actual student-facing notebooks, organized by chapter/grade.

After `./setup.sh`, notebooks import packages by name (`import mathcore`, `import elemutils`, `import lautils`) from any depth — no `sys.path` hacks. Adding a new subject means creating `subjects/<level>/<name>/` with its own `pyproject.toml`, a top-level package dir, and wiring it into `setup.sh`.

## Colab Compatibility (critical)

Every notebook runs in **two environments**: local JupyterLab and Google Colab. The bridge is `mathcore.notebook`:

- `colab_setup(repo=..., subject_package="subjects/<level>/<name>")` — first cell of every notebook. No-op locally; in Colab it clones the repo to `/content/` and pip-installs mathcore + the subject package. New notebooks must call this before any other imports.
- `setup_matplotlib(backend=...)` — use `"inline"` for Colab-safe static plots; `"widget"` (ipympl) gives richer local interactivity but degrades in Colab. When in doubt, prefer `inline` so Colab users are not broken.
- `is_colab()` — branch on this if a feature genuinely cannot work in Colab.

When adding interactive widgets, test mentally against both environments: ipywidgets work in both, but ipympl/`%matplotlib widget` and some Plotly features behave differently in Colab.

## Notebook Conventions

- Elementary notebooks target children with parent support: short sentences, big visuals, integer sliders, multiple-choice quizzes with encouraging feedback — styled via `mathcore.styles`' kid-friendly palette.
- University (linear algebra) notebooks are academic and map 1:1 to lecture sections of Poole, *Linear Algebra: A Modern Introduction, 4th ed.* Notebook filenames follow `<chapter>_<section>_<slug>.ipynb` (e.g. `2_2_gaussian_elimination.ipynb`) inside `ch<N>_<topic>/` folders.
- `CURRICULUM.md` is the topic index across grade levels — update it when adding notebooks so the Ctrl+F workflow keeps working.
- Gaussian elimination and similar exact-arithmetic flows use SymPy (not floats) — preserve this when extending `lautils/gauss.py`.

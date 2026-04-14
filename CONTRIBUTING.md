# Contributing to Math Wizard

Contributions are welcome: new notebooks, bug fixes, utility improvements, and documentation updates. This guide explains how everything fits together so your work lands cleanly.

## Table of Contents

- [Quick orientation](#quick-orientation)
- [Adding a new notebook](#adding-a-new-notebook)
- [Notebook conventions](#notebook-conventions)
- [Extending a utility package](#extending-a-utility-package)
- [Running locally](#running-locally)
- [Submitting a pull request](#submitting-a-pull-request)

---

## Quick orientation

Math Wizard is a multi-package Python monorepo. Each subject level is a pip-installable package:

| Package | Location | Imported as |
|---------|----------|-------------|
| `mathcore` | repo root | `import mathcore` |
| `elemutils` | `subjects/elementary/` | `import elemutils` |
| `secutils` | `subjects/secondary/` | `import secutils` |
| `lautils` | `subjects/university/linear-algebra/` | `import lautils` |
| `calc2utils` | `subjects/university/calculus2/` | `import calc2utils` |
| `discreteutils` | `subjects/university/discrete/` | `import discreteutils` |

Notebooks import from these packages by name. No `sys.path` manipulation. After `./setup.sh` all packages are installed in editable mode so edits to utility code are reflected immediately.

---

## Adding a new notebook

### 1. Find the right location

Check [CURRICULUM.md](CURRICULUM.md) for the entry you are filling. Rows marked **(planned)** are open targets. The path in the link is the exact file to create.

If you are proposing an entirely new topic, open a [New Notebook issue](https://github.com/Lawrence908/math-wizard/issues/new?template=new_notebook.yml) first to discuss placement and numbering before building.

### 2. Use the notebook template

Every notebook follows the same five-section structure:

```
1. Setup cell (colab_setup + imports)
2. Concept intro (markdown: what and why, before any code)
3. Visualization sections (markdown explanation + interactive widget or plot)
4. "Try it yourself" cells (open-ended exploration prompts)
5. Practice problems (self-check quiz with instant feedback)
```

**First cell of every notebook (copy this exactly):**

```python
from mathcore.notebook import colab_setup, setup_matplotlib
colab_setup(
    repo="Lawrence908/math-wizard",
    subject_package="subjects/<level>/<subject>",  # e.g. "subjects/elementary"
)
setup_matplotlib(backend="inline")  # use "widget" only if ipympl is essential
```

`colab_setup` is a no-op locally. In Google Colab it clones the repo and pip-installs the packages. Every notebook must call it before any other import.

### 3. Naming convention

**Elementary and secondary:**
```
subjects/elementary/notebooks/grade<N>_<topic>/<N>_<M>_<slug>.ipynb
```
Example: `subjects/elementary/notebooks/grade6_algebra/6_6_two_step_equations.ipynb`

**University:**
```
subjects/university/linear-algebra/notebooks/ch<N>_<topic>/<N>_<M>_<slug>.ipynb
subjects/university/calculus2/notebooks/section<N>_<topic>/<N>_<M>_<slug>.ipynb
subjects/university/discrete/notebooks/partA_combinatorics/<N>_<M>_<slug>.ipynb
```

### 4. Update CURRICULUM.md

Find the right grade or course section in [CURRICULUM.md](CURRICULUM.md), add a row for your notebook, and remove the `(planned)` marker if applicable. Also update the Status Summary table at the bottom.

### 5. Update the subject README

If your subject level has a README (the university subjects do), add a row to the notebook table in that file.

---

## Notebook conventions

These apply at every level. They are enforced in code review.

**Writing style:**
- No em dashes. Use commas, colons, parentheses, or separate sentences instead.
- Avoid decorative emojis. Only use functional ones (warning, checkmark) where they add real information.
- Elementary notebooks: short sentences, large visuals, encouraging feedback. Academic notebooks: standard mathematical terminology.

**Matplotlib:**
- Use `setup_matplotlib(backend="inline")` unless the notebook genuinely requires live pan/zoom or animation that only works in JupyterLab. `inline` works in both environments; `widget` breaks in Colab.
- Return figure objects from plotting functions so cells are composable.

**Widgets:**
- `ipywidgets` works in both JupyterLab and Colab.
- `ipympl` sliders (from `%matplotlib widget`) have limited Colab support. If you use them, note the limitation in a markdown cell.

**Exact arithmetic:**
- Gaussian elimination and any step-by-step arithmetic solver must use SymPy `Rational`, not NumPy floats. This matches textbook presentation and avoids floating-point display noise.

**Practice problems:**
- Use `mathcore.widgets.quiz_check()` for numerical answers and `mathcore.widgets.multiple_choice()` for multiple choice. Every notebook should have at least two practice problems at the end.

**Colab badge:**
- Add an "Open in Colab" badge as the first markdown cell after the title. Badge URL pattern:
  ```
  [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Lawrence908/math-wizard/blob/main/<path-to-notebook>)
  ```

---

## Extending a utility package

If your notebook needs a reusable function used by more than one notebook in the same subject, add it to the subject's utility package rather than defining it inline.

Follow the existing module structure: if the function is about plotting, add it to `plotting.py`; if it generates widget components, add it to `widgets.py`; and so on. If it genuinely doesn't fit any existing module, discuss in the PR before creating a new one.

Functions in utility modules should:
- Return objects (figures, widget boxes) rather than displaying them directly, so callers control where and how they appear.
- Have a short docstring describing parameters and return type.
- Work in both JupyterLab and Colab (or document clearly when they do not).

---

## Running locally

```bash
git clone https://github.com/Lawrence908/math-wizard.git
cd math-wizard
./setup.sh
source .venv/bin/activate
jupyter lab
```

To run a single notebook without JupyterLab:

```bash
jupyter nbconvert --to notebook --execute subjects/elementary/notebooks/grade3_multiplication/3_1_multiplication_as_groups.ipynb
```

There is no repo-level test suite yet. Verify your notebook runs clean with `Run > Run All Cells` before submitting.

---

## Submitting a pull request

1. Fork the repo and create a branch named `add/<slug>` or `fix/<slug>`.
2. Run all cells in your notebook from a clean kernel (Restart and Run All) and confirm there are no errors.
3. Check that the Colab badge URL is correct by clicking it.
4. Open the PR against `main`. Describe which notebook(s) you added or changed and what concept they cover.
5. Link the related issue if one exists.

For large additions (a new grade level or new university course), open an issue first. It is easier to discuss scope before work is done than after.

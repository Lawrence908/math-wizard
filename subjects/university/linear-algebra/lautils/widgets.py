"""Reusable ipywidgets components for interactive linear algebra notebooks."""

import numpy as np
import ipywidgets as widgets
from IPython.display import display, HTML, clear_output


def matrix_input(rows=2, cols=2, default=None, description="", dtype=float):
    """
    Create a grid of text inputs for entering a matrix.

    Returns a widget and a get_matrix() callable.
    """
    if default is None:
        default = np.zeros((rows, cols))
    default = np.asarray(default)

    cells = []
    for i in range(rows):
        row = []
        for j in range(cols):
            cell = widgets.FloatText(
                value=float(default[i, j]),
                layout=widgets.Layout(width="60px"),
                style={"description_width": "0px"},
            )
            row.append(cell)
        cells.append(row)

    grid_items = []
    for row in cells:
        for cell in row:
            grid_items.append(cell)

    grid = widgets.GridBox(
        children=grid_items,
        layout=widgets.Layout(
            grid_template_columns=f"repeat({cols}, 70px)",
            grid_gap="2px 2px",
        ),
    )

    if description:
        label = widgets.HTML(f"<b>{description}</b>")
        box = widgets.VBox([label, grid])
    else:
        box = widgets.VBox([grid])

    def get_matrix():
        M = np.zeros((rows, cols), dtype=dtype)
        for i in range(rows):
            for j in range(cols):
                M[i, j] = cells[i][j].value
        return M

    box.get_matrix = get_matrix
    return box


def vector_slider_2d(label="v", x_range=(-5, 5), y_range=(-5, 5),
                     default=(1, 0), step=0.1):
    """
    Two linked sliders for a 2D vector.

    Returns a widget and a get_vector() callable.
    """
    x_slider = widgets.FloatSlider(
        value=default[0], min=x_range[0], max=x_range[1], step=step,
        description=f"{label}_x:", continuous_update=True,
        layout=widgets.Layout(width="300px"),
    )
    y_slider = widgets.FloatSlider(
        value=default[1], min=y_range[0], max=y_range[1], step=step,
        description=f"{label}_y:", continuous_update=True,
        layout=widgets.Layout(width="300px"),
    )
    box = widgets.VBox([x_slider, y_slider])

    def get_vector():
        return np.array([x_slider.value, y_slider.value])

    box.get_vector = get_vector
    box.x_slider = x_slider
    box.y_slider = y_slider
    return box


def scalar_slider(label="c", value=1.0, min_val=-5.0, max_val=5.0, step=0.1):
    """A single scalar slider."""
    return widgets.FloatSlider(
        value=value, min=min_val, max=max_val, step=step,
        description=f"{label}:", continuous_update=True,
        layout=widgets.Layout(width="350px"),
    )


def step_through(steps, display_fn):
    """
    Create Previous/Next buttons for stepping through algorithm stages.

    Parameters
    ----------
    steps : list
        Each element is passed to display_fn.
    display_fn : callable
        Called with (step_data, step_index, total_steps) to render each step.
    """
    state = {"index": 0}
    output = widgets.Output()

    prev_btn = widgets.Button(description="Previous", icon="arrow-left",
                              layout=widgets.Layout(width="120px"))
    next_btn = widgets.Button(description="Next", icon="arrow-right",
                              layout=widgets.Layout(width="120px"))
    step_label = widgets.HTML()

    def update():
        i = state["index"]
        step_label.value = f"<b>Step {i + 1} of {len(steps)}</b>"
        prev_btn.disabled = (i == 0)
        next_btn.disabled = (i == len(steps) - 1)
        with output:
            clear_output(wait=True)
            display_fn(steps[i], i, len(steps))

    def on_prev(_):
        if state["index"] > 0:
            state["index"] -= 1
            update()

    def on_next(_):
        if state["index"] < len(steps) - 1:
            state["index"] += 1
            update()

    prev_btn.on_click(on_prev)
    next_btn.on_click(on_next)

    controls = widgets.HBox([prev_btn, step_label, next_btn])
    box = widgets.VBox([controls, output])
    update()
    return box


def quiz_check(question, correct_answer, tolerance=0.01):
    """
    Simple self-check widget: student types answer, gets immediate feedback.

    Parameters
    ----------
    question : str
        The question text.
    correct_answer : float or np.ndarray
        The correct answer.
    tolerance : float
        Acceptable absolute error.
    """
    q_html = widgets.HTML(f"<b>Practice:</b> {question}")
    answer_input = widgets.Text(
        placeholder="Your answer...",
        layout=widgets.Layout(width="200px"),
    )
    check_btn = widgets.Button(description="Check", button_style="primary",
                               layout=widgets.Layout(width="80px"))
    feedback = widgets.HTML()

    def on_check(_):
        try:
            user_answer = np.array(eval(answer_input.value), dtype=float)
            correct = np.asarray(correct_answer, dtype=float)
            if np.allclose(user_answer, correct, atol=tolerance):
                feedback.value = '<span style="color:green; font-weight:bold;">Correct!</span>'
            else:
                feedback.value = f'<span style="color:red;">Not quite. Try again!</span>'
        except Exception:
            feedback.value = '<span style="color:orange;">Could not parse your answer. Use numbers, e.g. 3.5 or [1, 2]</span>'

    check_btn.on_click(on_check)

    row = widgets.HBox([answer_input, check_btn, feedback])
    return widgets.VBox([q_html, row])


def dropdown_selector(options, description="Select:", callback=None):
    """Dropdown with optional callback on change."""
    dd = widgets.Dropdown(
        options=options,
        description=description,
        layout=widgets.Layout(width="300px"),
    )
    if callback:
        dd.observe(lambda change: callback(change["new"]) if change["name"] == "value" else None)
    return dd


def interactive_output_box(controls_dict, update_fn):
    """
    Convenience wrapper: given a dict of {name: widget}, create an output
    that updates when any control changes.

    Returns (controls_box, output_widget).
    """
    output = widgets.Output()

    def _update(**kwargs):
        with output:
            clear_output(wait=True)
            update_fn(**kwargs)

    interactive_out = widgets.interactive_output(_update, controls_dict)
    controls_box = widgets.VBox(list(controls_dict.values()))
    return controls_box, output

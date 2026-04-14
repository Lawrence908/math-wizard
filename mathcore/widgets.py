"""Universal interactive widgets -- quiz checks, steppers, celebrations."""

import random
import numpy as np
import ipywidgets as widgets
from IPython.display import display, HTML, clear_output


def quiz_check(question, correct_answer, tolerance=0.01, hint=None):
    """
    Self-check widget: student types answer, gets immediate feedback.

    Works for both elementary (single numbers) and university (arrays, fractions).
    """
    q_html = widgets.HTML(f"<b style='font-size:14px;'>{question}</b>")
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
                feedback.value = '<span style="color:green; font-weight:bold; font-size:14px;">✓ Correct!</span>'
            else:
                msg = 'Not quite. Try again!'
                if hint:
                    msg += f' <i>Hint: {hint}</i>'
                feedback.value = f'<span style="color:#E03131;">✗ {msg}</span>'
        except Exception:
            feedback.value = '<span style="color:orange;">Could not parse your answer. Use numbers, e.g. 3.5 or [1, 2]</span>'

    check_btn.on_click(on_check)
    row = widgets.HBox([answer_input, check_btn, feedback])
    return widgets.VBox([q_html, row])


def multiple_choice(question, choices, correct_index, hint=None):
    """
    Multiple choice question widget -- great for younger kids.

    Parameters
    ----------
    question : str
    choices : list of str
    correct_index : int
        Index (0-based) of the correct choice.
    """
    q_html = widgets.HTML(f"<b style='font-size:15px;'>{question}</b>")
    feedback = widgets.HTML()

    buttons = []
    for i, choice in enumerate(choices):
        btn = widgets.Button(
            description=str(choice),
            layout=widgets.Layout(width="120px", height="45px"),
            style={"font_weight": "bold"},
        )
        buttons.append(btn)

    def make_callback(idx):
        def on_click(_):
            if idx == correct_index:
                feedback.value = '<span style="color:green; font-weight:bold; font-size:16px;">⭐ Correct! Great job! ⭐</span>'
                buttons[idx].button_style = "success"
            else:
                msg = 'Try again!'
                if hint:
                    msg += f' <i>Hint: {hint}</i>'
                feedback.value = f'<span style="color:#E03131; font-size:14px;">✗ {msg}</span>'
                buttons[idx].button_style = "danger"
        return on_click

    for i, btn in enumerate(buttons):
        btn.on_click(make_callback(i))

    button_row = widgets.HBox(buttons)
    return widgets.VBox([q_html, button_row, feedback])


def fill_in_blank(template, correct_answer, hint=None):
    """
    Fill-in-the-blank widget: e.g., "__ x 4 = 20"

    Parameters
    ----------
    template : str
        Use __ as the blank placeholder. It will be replaced with an input field.
    correct_answer : number
    """
    parts = template.split("__")
    if len(parts) != 2:
        raise ValueError("Template must contain exactly one __")

    left = widgets.HTML(f"<span style='font-size:22px; font-weight:bold;'>{parts[0]}</span>")
    input_box = widgets.Text(
        placeholder="?",
        layout=widgets.Layout(width="60px"),
    )
    right = widgets.HTML(f"<span style='font-size:22px; font-weight:bold;'>{parts[1]}</span>")
    check_btn = widgets.Button(description="Check", button_style="primary")
    feedback = widgets.HTML()

    def on_check(_):
        try:
            user = float(input_box.value)
            if abs(user - correct_answer) < 0.01:
                feedback.value = '<span style="color:green; font-weight:bold; font-size:16px;">⭐ Correct! ⭐</span>'
            else:
                msg = 'Try again!'
                if hint:
                    msg += f' <i>Hint: {hint}</i>'
                feedback.value = f'<span style="color:#E03131;">✗ {msg}</span>'
        except ValueError:
            feedback.value = '<span style="color:orange;">Please enter a number</span>'

    check_btn.on_click(on_check)
    row = widgets.HBox([left, input_box, right, check_btn])
    return widgets.VBox([row, feedback])


def step_through(steps, display_fn):
    """
    Previous/Next buttons for stepping through algorithm stages.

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


def scalar_slider(label="c", value=1.0, min_val=-5.0, max_val=5.0, step=0.1):
    """A single scalar slider."""
    return widgets.FloatSlider(
        value=value, min=min_val, max=max_val, step=step,
        description=f"{label}:", continuous_update=True,
        layout=widgets.Layout(width="350px"),
    )


def int_slider(label="n", value=1, min_val=0, max_val=10):
    """An integer slider -- preferred for elementary math."""
    return widgets.IntSlider(
        value=value, min=min_val, max=max_val, step=1,
        description=f"{label}:", continuous_update=True,
        layout=widgets.Layout(width="350px"),
    )


def celebration(message="Awesome!"):
    """Display a celebration message with stars."""
    html = f'''
    <div style="text-align:center; padding:20px; background:linear-gradient(135deg, #FFD43B, #FFA94D);
                border-radius:15px; margin:10px;">
        <div style="font-size:36px;">⭐ 🎉 ⭐</div>
        <div style="font-size:24px; color:#fff; font-weight:bold; text-shadow:1px 1px 2px rgba(0,0,0,0.3);">
            {message}
        </div>
    </div>
    '''
    display(HTML(html))


def streak_counter():
    """A simple streak counter widget for timed drills."""
    state = {"correct": 0, "total": 0, "streak": 0, "best": 0}

    display_html = widgets.HTML()

    def render():
        display_html.value = f'''
        <div style="padding:10px; background:#E7F5FF; border-radius:8px; text-align:center;">
            <b>Correct:</b> {state["correct"]}/{state["total"]} &nbsp;|&nbsp;
            <b>Streak:</b> {state["streak"]} &nbsp;|&nbsp;
            <b>Best:</b> {state["best"]}
        </div>
        '''

    def record(correct):
        state["total"] += 1
        if correct:
            state["correct"] += 1
            state["streak"] += 1
            if state["streak"] > state["best"]:
                state["best"] = state["streak"]
        else:
            state["streak"] = 0
        render()

    render()
    display_html.record = record
    return display_html


def timed_drill(operation, difficulty=1, n_problems=10):
    """
    Generate a timed drill for basic arithmetic.

    Parameters
    ----------
    operation : str
        'add', 'subtract', 'multiply', 'divide'
    difficulty : int
        1 = numbers 1-10, 2 = numbers 1-20, 3 = numbers 1-100
    n_problems : int
    """
    max_n = {1: 10, 2: 20, 3: 100}[difficulty]
    problems = []
    for _ in range(n_problems):
        if operation == "add":
            a, b = random.randint(1, max_n), random.randint(1, max_n)
            q, ans = f"{a} + {b}", a + b
        elif operation == "subtract":
            a, b = random.randint(1, max_n), random.randint(1, max_n)
            if b > a: a, b = b, a
            q, ans = f"{a} - {b}", a - b
        elif operation == "multiply":
            a, b = random.randint(1, min(max_n, 12)), random.randint(1, min(max_n, 12))
            q, ans = f"{a} × {b}", a * b
        elif operation == "divide":
            b = random.randint(1, min(max_n, 12))
            ans = random.randint(1, 12)
            a = b * ans
            q, ans = f"{a} ÷ {b}", ans
        else:
            raise ValueError(f"Unknown operation: {operation}")
        problems.append((q, ans))

    state = {"index": 0, "correct": 0}
    question_html = widgets.HTML()
    answer_input = widgets.Text(placeholder="?", layout=widgets.Layout(width="80px"))
    submit_btn = widgets.Button(description="Submit", button_style="primary")
    feedback = widgets.HTML()
    progress = widgets.HTML()

    def show_question():
        if state["index"] >= len(problems):
            question_html.value = f'<h3 style="color:#51CF66;">Done! You got {state["correct"]}/{len(problems)} correct!</h3>'
            answer_input.disabled = True
            submit_btn.disabled = True
            return
        q, _ = problems[state["index"]]
        question_html.value = f'<div style="font-size:32px; font-weight:bold; color:#333;">{q} = ?</div>'
        progress.value = f'<div style="color:#666;">Question {state["index"]+1} of {len(problems)}</div>'
        answer_input.value = ""

    def on_submit(_):
        if state["index"] >= len(problems):
            return
        _, correct = problems[state["index"]]
        try:
            user = int(answer_input.value)
            if user == correct:
                state["correct"] += 1
                feedback.value = '<span style="color:green; font-weight:bold;">✓</span>'
            else:
                feedback.value = f'<span style="color:#E03131;">✗ (was {correct})</span>'
        except ValueError:
            feedback.value = '<span style="color:orange;">Enter a number</span>'
            return
        state["index"] += 1
        show_question()

    submit_btn.on_click(on_submit)
    answer_input.on_submit(on_submit)

    show_question()
    return widgets.VBox([
        progress,
        question_html,
        widgets.HBox([answer_input, submit_btn, feedback]),
    ])

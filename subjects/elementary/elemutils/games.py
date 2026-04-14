"""Game-like interactions for elementary math -- timed drills, matching games."""

import random
import ipywidgets as widgets
from IPython.display import display, HTML, clear_output

# Re-export the shared timed_drill from mathcore for convenience
from mathcore.widgets import timed_drill, streak_counter, fill_in_blank


def matching_game(pairs, title="Match the pairs!"):
    """
    Match equivalent representations (e.g., fraction bars to numbers).

    Parameters
    ----------
    pairs : list of (left_label, right_label)
        Each pair represents a matching pair.
    """
    n = len(pairs)
    left_labels = [p[0] for p in pairs]
    right_labels = [p[1] for p in pairs]
    random.shuffle(right_labels)

    state = {"selected_left": None, "matched": set()}

    title_html = widgets.HTML(f"<h3 style='color:#4DABF7;'>{title}</h3>")
    feedback = widgets.HTML()

    left_buttons = []
    right_buttons = []

    for i, label in enumerate(left_labels):
        btn = widgets.Button(description=str(label),
                             layout=widgets.Layout(width="130px", height="40px"))
        left_buttons.append(btn)

    for j, label in enumerate(right_labels):
        btn = widgets.Button(description=str(label),
                             layout=widgets.Layout(width="130px", height="40px"))
        right_buttons.append(btn)

    def make_left_callback(idx):
        def on_click(_):
            if idx in state["matched"]:
                return
            # Reset any previously selected
            for b in left_buttons:
                if b.button_style == "info":
                    b.button_style = ""
            left_buttons[idx].button_style = "info"
            state["selected_left"] = idx
        return on_click

    def make_right_callback(j):
        def on_click(_):
            if state["selected_left"] is None:
                feedback.value = '<span style="color:orange;">Select a left button first!</span>'
                return
            i = state["selected_left"]
            correct_right = pairs[i][1]
            if right_labels[j] == correct_right:
                left_buttons[i].button_style = "success"
                right_buttons[j].button_style = "success"
                left_buttons[i].disabled = True
                right_buttons[j].disabled = True
                state["matched"].add(i)
                state["selected_left"] = None
                if len(state["matched"]) == n:
                    feedback.value = '<span style="color:green; font-weight:bold; font-size:16px;">🎉 All matched! 🎉</span>'
                else:
                    feedback.value = '<span style="color:green;">✓ Match!</span>'
            else:
                left_buttons[i].button_style = "danger"
                right_buttons[j].button_style = "danger"
                feedback.value = '<span style="color:#E03131;">✗ Not a match. Try again.</span>'
                # Reset the failed buttons after a moment
                for b in [left_buttons[i], right_buttons[j]]:
                    b.button_style = ""
                state["selected_left"] = None
        return on_click

    for i, b in enumerate(left_buttons):
        b.on_click(make_left_callback(i))
    for j, b in enumerate(right_buttons):
        b.on_click(make_right_callback(j))

    left_col = widgets.VBox(left_buttons)
    right_col = widgets.VBox(right_buttons)
    game = widgets.HBox([left_col, widgets.HTML("&nbsp;&nbsp;&nbsp;"), right_col])

    return widgets.VBox([title_html, game, feedback])

"""Visual styles and color palettes for Math Wizard notebooks."""

# Kid-friendly palette (bright, cheerful)
KID_COLORS = {
    "red": "#FF6B6B",
    "orange": "#FFA94D",
    "yellow": "#FFD43B",
    "green": "#51CF66",
    "blue": "#4DABF7",
    "purple": "#CC5DE8",
    "pink": "#F783AC",
    "teal": "#20C997",
}

KID_COLOR_CYCLE = [
    KID_COLORS["red"],
    KID_COLORS["blue"],
    KID_COLORS["green"],
    KID_COLORS["orange"],
    KID_COLORS["purple"],
    KID_COLORS["teal"],
    KID_COLORS["pink"],
    KID_COLORS["yellow"],
]

# Academic palette (muted, professional -- matches linear algebra project)
ACADEMIC_COLORS = {
    "blue": "#2196F3",
    "red": "#F44336",
    "green": "#4CAF50",
    "orange": "#FF9800",
    "purple": "#9C27B0",
    "teal": "#00BCD4",
    "pink": "#E91E63",
}

ACADEMIC_COLOR_CYCLE = [
    ACADEMIC_COLORS["blue"],
    ACADEMIC_COLORS["red"],
    ACADEMIC_COLORS["green"],
    ACADEMIC_COLORS["orange"],
    ACADEMIC_COLORS["purple"],
    ACADEMIC_COLORS["teal"],
    ACADEMIC_COLORS["pink"],
]


def apply_kid_theme(fig=None, ax=None):
    """Apply larger fonts and rounded elements for elementary notebooks."""
    import matplotlib.pyplot as plt
    if fig is None and ax is None:
        fig = plt.gcf()
    if ax is None and fig is not None:
        axes = fig.get_axes()
    elif ax is not None:
        axes = [ax]
    else:
        axes = []

    for a in axes:
        a.tick_params(labelsize=13)
        a.title.set_fontsize(16)
        a.title.set_fontweight("bold")
        if a.get_xlabel():
            a.xaxis.label.set_fontsize(14)
        if a.get_ylabel():
            a.yaxis.label.set_fontsize(14)


def apply_academic_theme(fig=None, ax=None):
    """Apply clean academic style (default matplotlib with minor tweaks)."""
    import matplotlib.pyplot as plt
    if fig is None and ax is None:
        fig = plt.gcf()
    if ax is None and fig is not None:
        axes = fig.get_axes()
    elif ax is not None:
        axes = [ax]
    else:
        axes = []

    for a in axes:
        a.tick_params(labelsize=10)
        a.title.set_fontsize(13)
        if a.get_xlabel():
            a.xaxis.label.set_fontsize(11)
        if a.get_ylabel():
            a.yaxis.label.set_fontsize(11)

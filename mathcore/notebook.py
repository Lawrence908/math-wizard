"""Notebook setup helpers -- Colab detection and matplotlib configuration."""

import os
import sys
import subprocess


def is_colab():
    """Detect if running in Google Colab."""
    try:
        import google.colab  # noqa
        return True
    except ImportError:
        return False


def colab_setup(repo="Lawrence908/math-wizard", subject_package=None, branch="main"):
    """
    Handle Colab setup: clone the repo and install packages.

    If running locally, this is a no-op (assumes packages are already installed
    via setup.sh).

    Parameters
    ----------
    repo : str
        The GitHub repo in "owner/name" format.
    subject_package : str, optional
        Path to the subject package relative to repo root
        (e.g., 'subjects/elementary'). If None, only mathcore is installed.
    branch : str
        Git branch to clone.
    """
    if not is_colab():
        return  # Local run -- assume setup.sh was run

    target_dir = f"/content/{repo.split('/')[1]}"

    # Clone if not already present
    if not os.path.exists(target_dir):
        print("Cloning Math Wizard...")
        subprocess.run(
            ["git", "clone", "-q", "-b", branch,
             f"https://github.com/{repo}.git", target_dir],
            check=True,
        )

    # Install mathcore
    print("Installing mathcore...")
    subprocess.run(
        ["pip", "install", "-q", "-e", target_dir],
        check=True,
    )

    # Install subject package if specified
    if subject_package:
        subject_path = os.path.join(target_dir, subject_package)
        print(f"Installing {subject_package}...")
        subprocess.run(
            ["pip", "install", "-q", "-e", subject_path],
            check=True,
        )

    print("Setup complete!")


def setup_matplotlib(backend="inline"):
    """
    Configure matplotlib backend.

    Parameters
    ----------
    backend : str
        'inline' for static plots (full Colab compat), or 'widget' for ipympl
        (better locally but limited in Colab).
    """
    from IPython import get_ipython
    ipy = get_ipython()
    if ipy is None:
        return
    if backend == "widget":
        ipy.run_line_magic("matplotlib", "widget")
    else:
        ipy.run_line_magic("matplotlib", "inline")

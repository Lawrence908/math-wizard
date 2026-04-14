#!/usr/bin/env bash
set -e

echo "Setting up Math Wizard..."

if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

source .venv/bin/activate

echo "Installing base dependencies..."
pip install -q --upgrade pip
pip install -q -r requirements.txt

echo "Installing mathcore (core package)..."
pip install -q -e .

echo "Installing elemutils (elementary subject)..."
pip install -q -e subjects/elementary

# Install secondary package if it exists
if [ -f "subjects/secondary/pyproject.toml" ]; then
    echo "Installing secutils (secondary subject)..."
    pip install -q -e subjects/secondary
fi

# Install linear-algebra package if it exists
if [ -f "subjects/university/linear-algebra/pyproject.toml" ]; then
    echo "Installing lautils (linear algebra subject)..."
    pip install -q -e subjects/university/linear-algebra
fi

# Install calculus 2 package if it exists
if [ -f "subjects/university/calculus2/pyproject.toml" ]; then
    echo "Installing calc2utils (calculus 2 subject)..."
    pip install -q -e subjects/university/calculus2
fi

# Install discrete mathematics package if it exists
if [ -f "subjects/university/discrete/pyproject.toml" ]; then
    echo "Installing discreteutils (discrete mathematics subject)..."
    pip install -q -e subjects/university/discrete
fi

echo ""
echo "Setup complete! To get started:"
echo ""
echo "  source .venv/bin/activate"
echo "  jupyter lab"
echo ""
echo "Then navigate into subjects/elementary/notebooks/ or subjects/university/ for calc2, discrete, and linear-algebra."

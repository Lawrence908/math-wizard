#!/usr/bin/env bash
set -e

echo "Setting up Interactive Linear Algebra..."

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate
source .venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt

echo ""
echo "Setup complete! To get started:"
echo ""
echo "  source .venv/bin/activate"
echo "  jupyter lab notebooks/"
echo ""

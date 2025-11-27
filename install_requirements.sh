#!/bin/bash
set -e  # exit immediately on first error

# -----------------------------
# Install Python requirements
# into a virtual environment
# -----------------------------

PYTHON=python3
VENV_DIR="venv"

# 1. Check if requirements.txt exists
if [ ! -f "requirements.txt" ]; then
    echo "Error: requirements.txt not found in this directory."
    exit 1
fi

# 2. Create virtual environment if it doesn't exist
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment: $VENV_DIR/"
    $PYTHON -m venv "$VENV_DIR" || {
        echo
        echo "Failed to create virtual environment."
        echo "On Debian/Ubuntu, install it with:"
        echo "  sudo apt install python3-venv"
        exit 1
    }
fi

# 3. Check that activation script exists
if [ ! -f "$VENV_DIR/bin/activate" ]; then
    echo "Error: $VENV_DIR/bin/activate not found."
    echo "The venv may be broken. Try:"
    echo "  rm -rf $VENV_DIR"
    echo "  sudo apt install python3-venv"
    echo "  $PYTHON -m venv $VENV_DIR"
    exit 1
fi

# 4. Activate environment
echo "Activating virtual environment..."
# shellcheck disable=SC1090
source "$VENV_DIR/bin/activate"

# 5. Upgrade pip inside the venv
echo "Upgrading pip..."
pip install --upgrade pip

# 6. Install requirements
echo "Installing requirements from requirements.txt..."
pip install -r requirements.txt

# 7. Done
echo
echo "============================================"
echo "All requirements installed successfully into:"
echo "  $(pwd)/$VENV_DIR"
echo "Activate it with:"
echo "  source $VENV_DIR/bin/activate"
echo "============================================"

#!/bin/bash

# 1. Check if requirements.txt exists
if [ ! -f "requirements.txt" ]; then
    echo "Error: requirements.txt not found in this directory."
    exit 1
fi

# 2. Check Python
if ! command -v python3 &> /dev/null; then
    echo "Error: python3 is not installed."
    exit 1
fi

# 3. Create virtual environment
echo "Creating virtual environment: venv/"
python3 -m venv venv

# 4. Activate environment
echo "Activating virtual environment..."
source venv/bin/activate

# 5. Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# 6. Install requirements
echo "Installing requirements..."
pip install -r requirements.txt

# 7. Done
echo "All requirements installed successfully."

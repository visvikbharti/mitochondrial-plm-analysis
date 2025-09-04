#!/bin/bash
# Setup script for PLM Organelle Targeting Project
# Author: Vishal Bharti
# Date: September 2025

echo "Setting up PLM Organelle Targeting Project..."
echo "========================================="

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv plm_env

# Activate virtual environment
source plm_env/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "Installing requirements..."
pip install -r requirements.txt

echo "========================================="
echo "Setup complete!"
echo "To activate the environment, run: source plm_env/bin/activate"
echo "To test ESM-2, run: python src/test_esm2.py"
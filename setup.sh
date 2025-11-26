#!/bin/bash
# Setup script for ASP Warehouse Planner
# Author: Vijaikumar Meenakshi Nandakumar

set -e

echo "===================================="
echo "ASP Warehouse Planner Setup"
echo "===================================="
echo ""

# Check for Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed"
    echo "Please install Python 3.7 or higher"
    exit 1
fi
echo "✓ Python 3 found"

# Check for Clingo
if ! command -v clingo &> /dev/null; then
    echo "❌ Clingo is not installed"
    echo ""
    echo "Please install Clingo:"
    echo "  Ubuntu/Debian: sudo apt-get install gringo"
    echo "  macOS: brew install clingo"
    echo "  Conda: conda install -c potassco clingo"
    echo "  Or download from: https://github.com/potassco/clingo/releases"
    exit 1
fi
echo "✓ Clingo found: $(clingo --version | head -n 1)"

# Install Python dependencies
echo ""
echo "Installing Python dependencies..."
pip install -r requirements.txt --quiet
echo "✓ Python dependencies installed"

# Make scripts executable
echo ""
echo "Making scripts executable..."
chmod +x scripts/*.py
echo "✓ Scripts are executable"

# Run a test
echo ""
echo "Running a quick test..."
if clingo src/warehouse_planner.lp instances/instance1.lp --quiet=1,2 > /dev/null 2>&1; then
    echo "✓ Test passed! The planner is working correctly."
else
    echo "⚠ Test had issues, but installation is complete"
fi

echo ""
echo "===================================="
echo "Setup Complete! 🎉"
echo "===================================="
echo ""
echo "Quick start:"
echo "  1. Run a simple example:"
echo "     clingo src/warehouse_planner.lp instances/instance1.lp"
echo ""
echo "  2. Visualize a solution:"
echo "     python scripts/visualize.py -i instances/instance1.lp -s solution.txt"
echo ""
echo "  3. Run benchmarks:"
echo "     python scripts/benchmark.py"
echo ""
echo "For more information, see QUICKSTART.md and README.md"
echo ""

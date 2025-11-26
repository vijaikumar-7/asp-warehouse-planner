#!/bin/bash
# Git Initialization Script for ASP Warehouse Planner
# This script helps you set up Git and push to GitHub

echo "===================================="
echo "Git Setup for ASP Warehouse Planner"
echo "===================================="
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed"
    echo "Please install Git first: https://git-scm.com/downloads"
    exit 1
fi
echo "✓ Git is installed"

# Check if already a git repository
if [ -d ".git" ]; then
    echo "⚠️  This directory is already a Git repository"
    read -p "Do you want to reinitialize? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Exiting without changes"
        exit 0
    fi
    rm -rf .git
fi

# Initialize Git
echo ""
echo "Initializing Git repository..."
git init
echo "✓ Git repository initialized"

# Configure Git (if not already configured)
if [ -z "$(git config --global user.name)" ]; then
    read -p "Enter your name: " git_name
    git config --global user.name "$git_name"
fi

if [ -z "$(git config --global user.email)" ]; then
    read -p "Enter your email: " git_email
    git config --global user.email "$git_email"
fi

echo "✓ Git configured"
echo "  Name: $(git config --global user.name)"
echo "  Email: $(git config --global user.email)"

# Add all files
echo ""
echo "Adding files to Git..."
git add .
echo "✓ Files staged"

# Show status
echo ""
echo "Current status:"
git status --short

# Create initial commit
echo ""
read -p "Create initial commit? (Y/n): " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Nn]$ ]]; then
    git commit -m "Initial commit: ASP Warehouse Planner

Complete project including:
- ASP encoding for warehouse planning
- Sample instances
- Visualization and benchmarking tools
- Comprehensive documentation
- Test suite
- CI/CD pipeline

Based on ASP Challenge 2019 Automated Warehouse Scenario.
Developed at Arizona State University."
    echo "✓ Initial commit created"
fi

# Check for GitHub CLI
echo ""
if command -v gh &> /dev/null; then
    echo "✓ GitHub CLI detected"
    echo ""
    read -p "Create GitHub repository now? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        gh auth status &> /dev/null
        if [ $? -eq 0 ]; then
            echo "Creating repository on GitHub..."
            gh repo create asp-warehouse-planner \
                --public \
                --source=. \
                --description="Logic-driven planning for robotic shelf transport in automated warehouses using ASP" \
                --push
            echo "✓ Repository created and pushed to GitHub!"
        else
            echo "❌ Not authenticated with GitHub"
            echo "Run: gh auth login"
        fi
    fi
else
    echo "ℹ️  GitHub CLI not found"
    echo ""
    echo "To push to GitHub:"
    echo "1. Create a new repository on GitHub: https://github.com/new"
    echo "2. Name it: asp-warehouse-planner"
    echo "3. Don't initialize with README"
    echo "4. Then run:"
    echo ""
    echo "   git remote add origin https://github.com/YOUR_USERNAME/asp-warehouse-planner.git"
    echo "   git branch -M main"
    echo "   git push -u origin main"
    echo ""
    echo "Or install GitHub CLI for easier setup:"
    echo "   https://cli.github.com/"
fi

echo ""
echo "===================================="
echo "Git Setup Complete! ✅"
echo "===================================="
echo ""
echo "Next steps:"
echo "1. If not done already, push to GitHub (see above)"
echo "2. Add repository topics on GitHub"
echo "3. Create a release (v1.0.0)"
echo "4. Share your project!"
echo ""
echo "For detailed instructions, see GITHUB_SETUP.md"
echo ""

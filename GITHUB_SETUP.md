# GitHub Repository Setup Guide

This guide will help you publish your ASP Warehouse Planner project to GitHub.

## Prerequisites

1. GitHub account (create one at https://github.com if you don't have one)
2. Git installed on your computer
3. Completed project files (already done!)

## Step-by-Step Instructions

### Option 1: Using GitHub CLI (Recommended)

1. **Install GitHub CLI** (if not already installed):
   ```bash
   # macOS
   brew install gh
   
   # Ubuntu/Debian
   sudo apt install gh
   
   # Windows (using scoop)
   scoop install gh
   ```

2. **Authenticate with GitHub**:
   ```bash
   gh auth login
   ```
   Follow the prompts to authenticate.

3. **Navigate to project directory**:
   ```bash
   cd /path/to/asp-warehouse-planner
   ```

4. **Initialize Git and create repository**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: ASP Warehouse Planner"
   gh repo create asp-warehouse-planner --public --source=. --push
   ```

### Option 2: Using GitHub Website

1. **Go to GitHub** and create a new repository:
   - Visit https://github.com/new
   - Repository name: `asp-warehouse-planner`
   - Description: "Logic-driven planning for robotic shelf transport in automated warehouses using ASP"
   - Choose "Public"
   - Do NOT initialize with README (we already have one)
   - Click "Create repository"

2. **Initialize Git locally**:
   ```bash
   cd /path/to/asp-warehouse-planner
   git init
   git add .
   git commit -m "Initial commit: ASP Warehouse Planner"
   ```

3. **Connect to GitHub and push**:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/asp-warehouse-planner.git
   git branch -M main
   git push -u origin main
   ```

## Post-Setup Configuration

### 1. Add Repository Topics

On GitHub, add these topics to your repository:
- `answer-set-programming`
- `asp`
- `clingo`
- `automated-warehouse`
- `robot-planning`
- `multi-agent-systems`
- `constraint-programming`
- `logistics`

### 2. Enable GitHub Actions

GitHub Actions should automatically be enabled. Check the "Actions" tab to see CI/CD workflows.

### 3. Set Up Repository Settings

**GitHub Pages (Optional):**
- Go to Settings → Pages
- Source: Deploy from a branch
- Branch: main, folder: /docs
- This will host your documentation

**Branches:**
- Consider creating a `develop` branch for ongoing work
- Use `main` for stable releases

### 4. Add Collaborators (Optional)

If working with a team:
- Go to Settings → Collaborators
- Add team members

## Repository Structure

Your repository will contain:

```
asp-warehouse-planner/
├── .github/
│   └── workflows/
│       └── ci.yml              # CI/CD pipeline
├── docs/
│   ├── problem_specification.md
│   └── encoding_guide.md
├── examples/
├── instances/
│   ├── instance1.lp
│   └── instance2.lp
├── scripts/
│   ├── visualize.py
│   └── benchmark.py
├── src/
│   └── warehouse_planner.lp    # Main ASP encoding
├── tests/
│   └── test_basic.py
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE
├── QUICKSTART.md
├── README.md
├── requirements.txt
└── setup.sh
```

## Making Your First Release

1. **Create a tag**:
   ```bash
   git tag -a v1.0.0 -m "First stable release"
   git push origin v1.0.0
   ```

2. **Create a release on GitHub**:
   - Go to "Releases" → "Create a new release"
   - Choose tag: v1.0.0
   - Release title: "v1.0.0 - Initial Release"
   - Add release notes
   - Attach any compiled artifacts if needed
   - Click "Publish release"

## Customizing Your Repository

### Update README.md

Replace `yourusername` with your actual GitHub username:
```bash
sed -i 's/yourusername/YOUR_GITHUB_USERNAME/g' README.md
git add README.md
git commit -m "Update GitHub username in README"
git push
```

### Add Social Preview Image

1. Create a banner image (1280x640px)
2. Go to Settings → Options → Social preview
3. Upload your image

### Add Badges

Consider adding more badges to README.md:
- Build status
- Test coverage
- License
- Latest release
- DOI (if published)

## Maintaining Your Repository

### Regular Updates

```bash
# Make changes
git add .
git commit -m "Description of changes"
git push
```

### Creating Issues

Use GitHub Issues to:
- Track bugs
- Plan features
- Discuss improvements

### Pull Requests

For contributions:
1. Fork the repository
2. Create a feature branch
3. Make changes
4. Submit a pull request

## Marketing Your Project

1. **Add to your profile**: Pin the repository to your GitHub profile
2. **Share on social media**: LinkedIn, Twitter, Reddit (r/logic, r/programming)
3. **Academic venues**: Consider submitting to:
   - ASP competitions
   - AAAI conferences
   - arXiv.org
4. **Documentation site**: Use GitHub Pages or ReadTheDocs

## Getting a DOI

For academic citation, get a DOI through:
1. **Zenodo**: 
   - Link your GitHub account to Zenodo
   - Zenodo automatically archives releases
   - Each release gets a unique DOI

2. **Steps**:
   - Visit https://zenodo.org
   - Link GitHub repository
   - Create a release
   - Zenodo generates DOI automatically

## Useful Git Commands

```bash
# Check status
git status

# View commit history
git log --oneline

# Create a new branch
git checkout -b feature-name

# Switch branches
git checkout main

# Merge a branch
git merge feature-name

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Update from remote
git pull origin main

# View remote URLs
git remote -v
```

## Troubleshooting

### Large Files

If you have large files (>50MB):
```bash
# Use Git LFS
git lfs install
git lfs track "*.pdf"
git add .gitattributes
```

### Authentication Issues

Use personal access token instead of password:
1. GitHub Settings → Developer settings → Personal access tokens
2. Generate new token with `repo` scope
3. Use token as password when pushing

### Merge Conflicts

```bash
# Resolve conflicts in files
git add resolved-files
git commit -m "Resolve merge conflicts"
```

## Next Steps

1. ✅ Push to GitHub
2. 📝 Write comprehensive README
3. 🏷️ Add topics and description
4. 🎯 Create first release
5. 📣 Share your project
6. 🌟 Star your own repo (why not!)

## Resources

- [GitHub Docs](https://docs.github.com)
- [Git Documentation](https://git-scm.com/doc)
- [GitHub Actions](https://docs.github.com/en/actions)
- [Markdown Guide](https://www.markdownguide.org)

Good luck with your repository! 🚀

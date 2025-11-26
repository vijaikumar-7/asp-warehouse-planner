# Contributing to ASP Warehouse Planner

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## How to Contribute

### Reporting Bugs

If you find a bug, please open an issue with:
- A clear, descriptive title
- Steps to reproduce the problem
- Expected behavior vs actual behavior
- Instance file (if applicable)
- Clingo version and operating system

### Suggesting Enhancements

Enhancement suggestions are welcome! Please open an issue with:
- Clear description of the enhancement
- Use case or motivation
- Possible implementation approach (optional)

### Pull Requests

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/asp-warehouse-planner.git
   cd asp-warehouse-planner
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Write clear, commented code
   - Follow existing code style
   - Add tests for new functionality
   - Update documentation as needed

4. **Test your changes**
   ```bash
   # Run tests
   python -m pytest tests/ -v
   
   # Test on sample instances
   clingo src/warehouse_planner.lp instances/instance1.lp
   ```

5. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add feature: description of changes"
   ```

6. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Open a Pull Request**
   - Provide a clear description of changes
   - Reference any related issues
   - Include test results

## Development Guidelines

### Code Style

**ASP Code:**
- Use meaningful predicate names
- Comment complex rules
- Group related rules together
- Use consistent indentation (2 spaces)

**Python Code:**
- Follow PEP 8 style guide
- Use type hints where applicable
- Write docstrings for functions/classes
- Keep functions focused and concise

### Testing

- Write tests for new features
- Ensure all existing tests pass
- Test on multiple instance sizes
- Verify constraint enforcement

### Documentation

- Update README.md for major changes
- Add/update docstrings
- Document new ASP predicates
- Include examples where helpful

## Project Structure

```
asp-warehouse-planner/
├── src/               # ASP encoding files
├── instances/         # Test instances
├── tests/            # Python test files
├── scripts/          # Utility scripts
├── docs/             # Documentation
└── examples/         # Example usage
```

## Adding New Features

### Adding New Constraints

1. Add constraint to `src/warehouse_planner.lp`
2. Document the constraint purpose
3. Add test case to verify enforcement
4. Update documentation

### Adding New Instances

1. Create instance file in `instances/`
2. Follow existing format
3. Test for satisfiability
4. Document instance characteristics

### Adding New Scripts

1. Create script in `scripts/`
2. Add shebang and make executable
3. Include help/usage information
4. Update requirements.txt if needed

## Commit Message Guidelines

Use clear, descriptive commit messages:

```
Add feature: brief description

Longer explanation of the change, why it was made,
and any important details.

Fixes #issue_number
```

**Commit types:**
- `Add:` New feature or file
- `Fix:` Bug fix
- `Update:` Modification to existing feature
- `Refactor:` Code restructuring
- `Docs:` Documentation changes
- `Test:` Test additions or modifications

## Review Process

Pull requests will be reviewed for:
- Code quality and style
- Test coverage
- Documentation completeness
- Compatibility with existing code
- Performance implications

## Getting Help

- Open an issue for questions
- Join discussions in existing issues
- Email: vmeenak2@asu.edu

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on the code, not the person
- Help others learn and grow

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to ASP Warehouse Planner! 🚀

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Future features will be listed here

### Changed
- Future changes will be listed here

### Fixed
- Future bug fixes will be listed here

## [1.0.0] - 2025-11-25

### Added
- Initial release of ASP Warehouse Planner
- Core ASP encoding for warehouse robot coordination
- Support for multiple robots and shelves
- Collision avoidance constraints
- No-swap position constraints
- Highway cell restrictions
- Order fulfillment with partial deliveries
- Makespan optimization
- Sample instances (instance1.lp, instance2.lp)
- Python visualization tool (`scripts/visualize.py`)
- Benchmarking tool (`scripts/benchmark.py`)
- Comprehensive test suite
- Documentation:
  - Problem specification
  - ASP encoding guide
  - Quick start guide
  - Contributing guidelines
- GitHub Actions CI/CD pipeline
- MIT License

### Features

#### ASP Encoding
- Time-stepped planning with configurable horizon
- Robot action generation (move, pickup, deliver, putdown, idle)
- Frame axioms for state persistence
- Movement direction handling (N, S, E, W)
- Carrying state management
- Product quantity tracking
- Order fulfillment tracking

#### Constraints
- No robot collisions
- No position swapping between robots
- Valid movement (within grid boundaries)
- Highway restrictions (no shelf placement)
- Single shelf carrying capacity
- Delivery location restrictions (picking stations only)
- Product availability checks
- Order completion requirements

#### Optimization
- Minimize makespan (total completion time)
- Efficient action sequencing

#### Tooling
- Animated visualization of robot movements
- Performance benchmarking across multiple instances
- Automated testing with pytest
- CI/CD with GitHub Actions

### Project Structure
```
asp-warehouse-planner/
├── src/              # ASP encoding
├── instances/        # Test cases
├── scripts/          # Python utilities
├── tests/           # Test suite
├── docs/            # Documentation
└── examples/        # Usage examples
```

### Requirements
- Clingo 5.4.0 or higher
- Python 3.7+ (optional, for visualization)
- matplotlib, numpy, pytest (Python dependencies)

### Known Limitations
- Solving time increases significantly for large instances (>20x20 grid, >5 robots)
- No dynamic replanning support
- No heuristic guidance for solver
- Limited to single-floor warehouses

### Acknowledgments
- Based on ASP Challenge 2019 Automated Warehouse Scenario
- Developed at Arizona State University
- Built with Clingo ASP solver

---

## Version History

### Versioning Scheme

- **MAJOR**: Incompatible ASP encoding changes
- **MINOR**: Backward-compatible functionality additions
- **PATCH**: Backward-compatible bug fixes

### Future Roadmap

#### v1.1.0 (Planned)
- [ ] Additional instances of varying complexity
- [ ] Heuristic-guided solving
- [ ] Performance optimizations
- [ ] Enhanced visualization options

#### v1.2.0 (Planned)
- [ ] Multi-objective optimization
- [ ] Dynamic replanning support
- [ ] Hierarchical planning for large warehouses
- [ ] RESTful API for integration

#### v2.0.0 (Future)
- [ ] Multi-floor warehouse support
- [ ] Battery management for robots
- [ ] Priority-based order scheduling
- [ ] Machine learning integration

---

## How to Update This Changelog

When making changes:

1. Add items under [Unreleased] section
2. Categorize as: Added, Changed, Deprecated, Removed, Fixed, Security
3. When releasing, move [Unreleased] items to new version section
4. Update version number following semantic versioning
5. Add release date in YYYY-MM-DD format

Example:
```markdown
## [1.1.0] - 2025-12-15

### Added
- New instance generator script
- Support for priority orders

### Fixed
- Issue #42: Robot collision in tight corners
```

---

[Unreleased]: https://github.com/yourusername/asp-warehouse-planner/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/yourusername/asp-warehouse-planner/releases/tag/v1.0.0

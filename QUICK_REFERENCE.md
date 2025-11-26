# Quick Reference Card

## 🚀 Essential Commands

### Running the Planner
```bash
# Basic run
clingo src/warehouse_planner.lp instances/instance1.lp

# With custom horizon
clingo src/warehouse_planner.lp instances/instance1.lp -c horizon=30

# Optimize
clingo src/warehouse_planner.lp instances/instance1.lp --opt-mode=optN

# Save output
clingo src/warehouse_planner.lp instances/instance1.lp > solution.txt

# Verbose mode
clingo src/warehouse_planner.lp instances/instance1.lp --verbose=2

# Parallel solving (4 threads)
clingo src/warehouse_planner.lp instances/instance1.lp -t 4
```

### Visualization
```bash
# Display animation
python scripts/visualize.py -i instances/instance1.lp -s solution.txt

# Save as GIF
python scripts/visualize.py -i instances/instance1.lp -s solution.txt -o animation.gif
```

### Benchmarking
```bash
# Run all instances
python scripts/benchmark.py

# Custom settings
python scripts/benchmark.py --horizon 30 --timeout 60

# Save results
python scripts/benchmark.py -o results.json
```

### Testing
```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test
python -m pytest tests/test_basic.py::TestWarehousePlanner::test_instance1_satisfiable -v
```

## 📁 Project Structure Quick Map

```
asp-warehouse-planner/
├── 📄 README.md              ← Start here!
├── 📄 QUICKSTART.md          ← 5-minute guide
├── 📄 PROJECT_SUMMARY.md     ← Package overview
├── 📄 GITHUB_SETUP.md        ← Publishing guide
│
├── 📂 src/
│   └── warehouse_planner.lp  ← Main ASP code
│
├── 📂 instances/
│   ├── instance1.lp          ← Simple example
│   └── instance2.lp          ← Medium example
│
├── 📂 scripts/
│   ├── visualize.py          ← Animation tool
│   └── benchmark.py          ← Performance testing
│
├── 📂 tests/
│   └── test_basic.py         ← Unit tests
│
├── 📂 docs/
│   ├── problem_specification.md
│   └── encoding_guide.md
│
└── 🔧 setup.sh               ← Automated setup
└── 🔧 init-git.sh            ← Git initialization
```

## 🔧 Setup Checklist

- [ ] Install Clingo
- [ ] Install Python 3.7+
- [ ] Run `./setup.sh`
- [ ] Test: `clingo src/warehouse_planner.lp instances/instance1.lp`
- [ ] (Optional) `pip install -r requirements.txt`

## 🐙 GitHub Workflow

```bash
# 1. Initialize Git
./init-git.sh

# OR manually:
git init
git add .
git commit -m "Initial commit"

# 2. Create GitHub repo
gh repo create asp-warehouse-planner --public --source=. --push

# OR manually:
# Create repo on github.com, then:
git remote add origin https://github.com/USERNAME/asp-warehouse-planner.git
git push -u origin main

# 3. Make changes
git add .
git commit -m "Description"
git push
```

## 📝 Creating Custom Instances

```prolog
% Grid cells
init(object(node,1),value(at,pair(X,Y))).

% Robot at position
init(object(robot,R),value(at,pair(X,Y))).

% Shelf at position
init(object(shelf,S),value(at,pair(X,Y))).

% Product on shelf
init(object(product,P),value(on,pair(S,Quantity))).

% Picking station
init(object(pickingStation,PS),value(at,pair(X,Y))).

% Order
init(object(order,O),value(pickingStation,PS)).
init(object(order,O),value(line,pair(P,Quantity))).

% Highway (optional)
init(object(highway,H),value(at,pair(X,Y))).
```

## 🐛 Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| UNSATISFIABLE | Increase horizon: `-c horizon=30` |
| Command not found: clingo | Install Clingo (see README) |
| Import errors (Python) | `pip install -r requirements.txt` |
| Slow solving | Use `-t 4` for parallel solving |
| Permission denied | `chmod +x script.sh` |

## 📊 Output Format

```prolog
occurs(object(robot,R), Action, Time)
```

**Actions:**
- `move(DX,DY)` - Move by direction (DX,DY)
- `pickup` - Pick up shelf
- `putdown` - Put down shelf
- `deliver(O,P,Q)` - Deliver Q units of product P for order O
- `idle` - Do nothing (not shown in output)

## 🎯 Key Constraints

✓ No robot collisions  
✓ No position swapping  
✓ No shelves on highways  
✓ Single shelf carry  
✓ Valid movements only  
✓ Deliver at correct stations  

## 📈 Performance Tips

1. **Small instances first** - Test with 5x5 grids
2. **Increase horizon** - If UNSAT, try larger horizon
3. **Use parallel** - `-t 4` for multi-core
4. **Optimize settings** - `--opt-mode=optN`
5. **Simplify** - Reduce robots/shelves for testing

## 🔗 Important Links

- **Clingo**: https://potassco.org/clingo/
- **ASP Guide**: https://potassco.org/doc/
- **Challenge**: http://www.mat.unical.it/~dodaro/aspchallenge2019/
- **GitHub**: https://github.com

## 📧 Need Help?

1. Check documentation in `docs/`
2. Review QUICKSTART.md
3. Open issue on GitHub
4. Email: vmeenak2@asu.edu

## 💡 Pro Tips

- Use `--quiet=1,2` for cleaner output
- Save solutions with `> output.txt`
- Test small before scaling up
- Read encoding_guide.md for deep dive
- Contribute improvements via PR!

---

**Version**: 1.0.0  
**Last Updated**: 2025-11-25  
**Author**: Vijaikumar Meenakshi Nandakumar

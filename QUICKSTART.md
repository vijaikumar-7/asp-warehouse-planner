# Quick Start Guide

Get up and running with ASP Warehouse Planner in 5 minutes!

## Prerequisites

Install Clingo (ASP solver):

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install gringo
```

**macOS:**
```bash
brew install clingo
```

**Conda:**
```bash
conda install -c potassco clingo
```

**Windows:**
Download from [Potassco](https://github.com/potassco/clingo/releases)

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/asp-warehouse-planner.git
cd asp-warehouse-planner

# (Optional) Install Python dependencies for visualization
pip install -r requirements.txt
```

## Your First Run

### 1. Run a Simple Example

```bash
clingo src/warehouse_planner.lp instances/instance1.lp
```

You should see output like:
```
occurs(object(robot,1),move(1,0),1)
occurs(object(robot,1),move(0,1),2)
occurs(object(robot,1),pickup,3)
...
SATISFIABLE

Optimization: 15
```

### 2. Save the Solution

```bash
clingo src/warehouse_planner.lp instances/instance1.lp > solution.txt
```

### 3. Visualize the Solution (Optional)

```bash
python scripts/visualize.py -i instances/instance1.lp -s solution.txt
```

## Understanding the Output

The solution consists of `occurs/3` predicates:

```prolog
occurs(object(robot,R), Action, Time)
```

**Examples:**
- `occurs(object(robot,1),move(1,0),5)` - Robot 1 moves east at time 5
- `occurs(object(robot,1),pickup,7)` - Robot 1 picks up a shelf at time 7
- `occurs(object(robot,1),deliver(1,1,3),12)` - Robot 1 delivers 3 units of product 1 for order 1 at time 12

## Common Use Cases

### Adjust Time Horizon

If the problem is unsatisfiable, try increasing the horizon:

```bash
clingo src/warehouse_planner.lp instances/instance1.lp -c horizon=30
```

### Find All Solutions

```bash
clingo src/warehouse_planner.lp instances/instance1.lp 0
```

The `0` tells Clingo to find all solutions.

### Find Optimal Solution

```bash
clingo src/warehouse_planner.lp instances/instance1.lp --opt-mode=optN
```

This ensures you get the solution with minimum makespan.

### Verbose Output

```bash
clingo src/warehouse_planner.lp instances/instance1.lp --verbose=2
```

Shows detailed solving information.

## Creating Your Own Instance

Create a file `my_instance.lp`:

```prolog
% 3x3 Grid
init(object(node,1),value(at,pair(1,1))).
init(object(node,2),value(at,pair(2,1))).
init(object(node,3),value(at,pair(3,1))).
init(object(node,4),value(at,pair(1,2))).
init(object(node,5),value(at,pair(2,2))).
init(object(node,6),value(at,pair(3,2))).
init(object(node,7),value(at,pair(1,3))).
init(object(node,8),value(at,pair(2,3))).
init(object(node,9),value(at,pair(3,3))).

% Robot at (1,1)
init(object(robot,1),value(at,pair(1,1))).

% Shelf at (2,2) with 5 units of product 1
init(object(shelf,1),value(at,pair(2,2))).
init(object(product,1),value(on,pair(1,5))).

% Picking station at (3,3)
init(object(pickingStation,1),value(at,pair(3,3))).

% Order: 3 units of product 1 at station 1
init(object(order,1),value(pickingStation,1)).
init(object(order,1),value(line,pair(1,3))).
```

Run it:
```bash
clingo src/warehouse_planner.lp my_instance.lp
```

## Benchmarking

Test multiple instances:

```bash
python scripts/benchmark.py --instances instances/ --timeout 60
```

## Troubleshooting

### "UNSATISFIABLE"

**Possible causes:**
- Time horizon too small (increase with `-c horizon=30`)
- Instance is actually unsolvable (check your constraints)
- Conflicting requirements (e.g., shelf on highway)

**Solution:**
```bash
clingo src/warehouse_planner.lp instances/instance1.lp -c horizon=40
```

### "Command not found: clingo"

**Solution:** Install Clingo (see Prerequisites)

### Very Slow Solving

**Possible causes:**
- Instance too large
- Many robots/shelves
- Complex constraints

**Solutions:**
- Reduce grid size
- Decrease number of entities
- Add heuristics
- Use parallel solving: `clingo -t 4 ...`

### Python Scripts Not Working

**Solution:** Install dependencies:
```bash
pip install -r requirements.txt
```

## Next Steps

1. 📖 Read the [Problem Specification](docs/problem_specification.md)
2. 🧠 Learn the [ASP Encoding](docs/encoding_guide.md)
3. 🧪 Run the [test suite](tests/)
4. 🎨 Try [visualization](scripts/visualize.py)
5. 🚀 Create your own instances

## Getting Help

- 📝 Open an issue on GitHub
- 📧 Email: vmeenak2@asu.edu
- 📚 Check the [documentation](docs/)

## Examples

See `examples/` directory for:
- Tutorial notebooks
- Complex instances
- Advanced use cases

Happy planning! 🤖📦

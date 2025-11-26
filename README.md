# ASP Warehouse Planner 🤖📦

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![ASP](https://img.shields.io/badge/ASP-Clingo-blue.svg)](https://potassco.org/)
[![Python](https://img.shields.io/badge/Python-3.7%2B-blue.svg)](https://www.python.org/)

A logic-driven planning system for automated warehouse operations using Answer Set Programming (ASP). This project demonstrates how declarative programming can solve complex multi-agent coordination problems in industrial automation.

## 🎯 Overview

This project implements an ASP-based planner for robotic shelf transport in automated warehouses. Robots navigate a grid-based warehouse to:
- Pick up shelves containing products
- Transport them to picking stations
- Deliver products to fulfill customer orders
- Avoid collisions and deadlocks
- Minimize overall completion time (makespan)

Based on the [ASP Challenge 2019 Automated Warehouse Scenario](http://www.mat.unical.it/~dodaro/aspchallenge2019/).

## ✨ Key Features

- **Collision-Free Navigation**: Robots maintain safe distances and avoid conflicts
- **Multi-Agent Coordination**: Handles concurrent robot operations
- **Partial Order Fulfillment**: Supports incremental deliveries across multiple trips
- **Makespan Optimization**: Minimizes total completion time
- **Flexible Constraints**: Highway cells, picking stations, and spatial restrictions
- **Declarative Approach**: No manual search algorithms - just logical rules

## 🚀 Quick Start

### Prerequisites

- [Clingo](https://potassco.org/clingo/) (version 5.4.0 or higher)
- Python 3.7+ (optional, for visualization and testing)

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/asp-warehouse-planner.git
cd asp-warehouse-planner

# Install Clingo (Ubuntu/Debian)
sudo apt-get install gringo

# Or using conda
conda install -c potassco clingo

# Install Python dependencies (optional)
pip install -r requirements.txt
```

### Running the Planner

```bash
# Run with a sample instance
clingo src/warehouse_planner.lp instances/instance1.lp

# With optimization and output
clingo src/warehouse_planner.lp instances/instance1.lp --opt-mode=optN

# Run with custom time horizon
clingo src/warehouse_planner.lp instances/instance1.lp -c horizon=30
```

## 📁 Project Structure

```
asp-warehouse-planner/
├── src/
│   ├── warehouse_planner.lp      # Main ASP encoding
│   ├── constraints.lp             # Safety and operational constraints
│   └── optimization.lp            # Makespan optimization rules
├── instances/
│   ├── instance1.lp               # Simple 5x5 warehouse
│   ├── instance2.lp               # Medium 10x10 warehouse
│   ├── instance3.lp               # Complex scenario with obstacles
│   └── instance5.lp               # Large-scale test case
├── tests/
│   ├── test_basic.py              # Unit tests
│   └── test_instances.py          # Integration tests
├── scripts/
│   ├── visualize.py               # Plan visualization tool
│   ├── benchmark.py               # Performance benchmarking
│   └── generate_instance.py       # Random instance generator
├── docs/
│   ├── problem_specification.md   # Detailed problem description
│   ├── encoding_guide.md          # ASP encoding explanation
│   └── api_reference.md           # Python API documentation
├── examples/
│   └── tutorial.ipynb             # Interactive tutorial
├── README.md
├── LICENSE
├── requirements.txt
└── .gitignore
```

## 📖 Problem Description

### Grid Environment

The warehouse is modeled as a 2D grid containing:
- **Nodes**: Navigable cells
- **Robots**: Mobile agents that can carry shelves
- **Shelves**: Storage units containing products
- **Picking Stations**: Where orders are fulfilled
- **Highway Cells**: Reserved lanes (shelves cannot be placed here)

### Robot Actions

Each robot can perform exactly one action per time step:
1. **Move**: Navigate to an adjacent cell (north, south, east, west)
2. **Pickup**: Lift a shelf at the current position
3. **Deliver**: Transfer products from carried shelf to fulfill an order
4. **Putdown**: Place the carried shelf at the current position
5. **Idle**: Remain stationary

### Constraints

- No two robots can occupy the same cell simultaneously
- Robots cannot swap positions in a single step
- Shelves cannot be placed on highway cells
- Robots can only carry one shelf at a time
- Orders must be delivered at their designated picking stations
- Delivery amounts cannot exceed available inventory

## 🔬 How It Works

### 1. State Representation

The warehouse state is encoded using logical facts:
```prolog
position(robot(1), pair(2,3), 5).    % Robot 1 at (2,3) at time 5
carries(robot(1), shelf(2), 5).      % Robot 1 carrying shelf 2
on(product(1), shelf(2), 5, 5).      % 5 units of product 1 on shelf 2
orders(order(1), product(1), 3, 5).  % Order 1 needs 3 units of product 1
```

### 2. Action Generation

ASP generates all possible action sequences:
```prolog
1 { move(R,DX,DY,T) : direction(DX,DY);
    pickup(R,T); putdown(R,T);
    deliver(R,O,P,Q,T) : order(O), product(P), quantity(Q);
    idle(R,T) } 1 :- robot(R), step(T).
```

### 3. Constraint Enforcement

Safety rules eliminate invalid plans:
```prolog
% No collisions
:- position(robot(R1),pair(X,Y),T), 
   position(robot(R2),pair(X,Y),T), 
   R1 != R2.

% No position swapping
:- position(robot(R1),pair(X1,Y1),T-1), 
   position(robot(R2),pair(X2,Y2),T-1),
   position(robot(R1),pair(X2,Y2),T), 
   position(robot(R2),pair(X1,Y1),T),
   R1 != R2, |X1-X2| + |Y1-Y2| = 1.
```

### 4. Optimization

Minimize the time to complete all deliveries:
```prolog
#minimize { T : last_action(T) }.
```

## 📊 Example Instance

```prolog
% 5x5 Grid
init(object(node,1),value(at,pair(1,1))).
init(object(node,2),value(at,pair(1,2))).
% ... more nodes

% Robot at position (1,1)
init(object(robot,1),value(at,pair(1,1))).

% Shelf at position (3,3) with products
init(object(shelf,1),value(at,pair(3,3))).
init(object(product,1),value(on,pair(1,5))).

% Order requiring 3 units of product 1 at station 1
init(object(order,1),value(pickingStation,1)).
init(object(order,1),value(line,pair(1,3))).

% Picking station at position (2,2)
init(object(pickingStation,1),value(at,pair(2,2))).
```

## 🎨 Visualization

Use the included visualization tool to see robot movements:

```bash
python scripts/visualize.py --solution output.txt --instance instances/instance1.lp
```

This generates an animated visualization showing:
- Robot paths
- Shelf movements
- Order fulfillment progress
- Collision-free navigation

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
python -m pytest tests/

# Run specific test
python -m pytest tests/test_basic.py -v

# Test a specific instance
clingo src/warehouse_planner.lp instances/instance1.lp --verbose
```

## 📈 Performance

Tested across various warehouse configurations:

| Instance | Grid Size | Robots | Shelves | Orders | Solving Time | Makespan |
|----------|-----------|--------|---------|--------|--------------|----------|
| 1        | 5x5       | 1      | 2       | 2      | 0.05s        | 15       |
| 2        | 10x10     | 2      | 4       | 4      | 1.2s         | 28       |
| 3        | 15x15     | 3      | 6       | 5      | 8.5s         | 42       |
| 5        | 20x20     | 5      | 10      | 8      | 45s          | 67       |

*Benchmarked on Intel i7-9700K @ 3.60GHz*

## 🔧 Configuration

Adjust the time horizon in the encoding:

```prolog
#const horizon = 20.  % Default: 20 steps
```

Or pass it as a command-line parameter:
```bash
clingo src/warehouse_planner.lp instances/instance1.lp -c horizon=30
```

## 🚧 Future Enhancements

- [ ] Heuristic-guided search for faster solving
- [ ] Dynamic replanning for real-time order arrivals
- [ ] Hierarchical planning for large warehouses
- [ ] Learning-based robot coordination
- [ ] Deadlock prediction and prevention
- [ ] Multi-objective optimization (energy, time, throughput)
- [ ] Integration with ROS for physical robot deployment

## 📚 References

1. **Lifschitz, V.** (2008). *What is Answer Set Programming?* AAAI Conference on Artificial Intelligence.
2. **Gebser, M., Obermeier, P., et al.** (2019). *ASP Challenge: Automated Warehouse Scenario.*
3. **Gelfond, M., & Kahl, Y.** (2014). *Knowledge Representation, Reasoning, and the Design of Intelligent Agents.* Cambridge University Press.
4. **Gebser, M., Kaminski, R., Kaufmann, B., & Schaub, T.** (2012). *Answer Set Solving in Practice.* Morgan & Claypool Publishers.

## 👤 Author

**Vijaikumar Meenakshi Nandakumar**
- Email: vmeenak2@asu.edu
- University: Arizona State University

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- ASP Challenge 2019 organizers for the problem specification
- Potassco team for developing Clingo
- Arizona State University for academic support

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📞 Support

For questions or issues, please:
- Open an issue on GitHub
- Email: vmeenak2@asu.edu
- Check the [documentation](docs/)

---

⭐ Star this repository if you find it helpful!

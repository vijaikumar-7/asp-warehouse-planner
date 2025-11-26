# Problem Specification

## Overview

The Automated Warehouse Planning problem involves coordinating multiple robots to transport shelves containing products to designated picking stations for order fulfillment. This problem is based on the ASP Challenge 2019 Automated Warehouse Scenario.

## Environment

### Grid Layout

The warehouse is represented as a 2D grid where each cell is identified by coordinates (X, Y).

**Cell Types:**
- **Node**: Regular navigable cells where robots can move
- **Highway**: Special lanes reserved for robot movement (shelves cannot be placed here)
- **Picking Station**: Designated locations where orders are fulfilled

### Entities

**Robots:**
- Mobile agents that can navigate the grid
- Can carry at most one shelf at a time
- Must perform exactly one action per time step

**Shelves:**
- Storage units that contain products
- Can be picked up, transported, and put down by robots
- Cannot be placed on highway cells

**Products:**
- Items stored on shelves
- Each shelf can contain multiple types of products with quantities
- Products are delivered from shelves to fulfill orders

**Orders:**
- Customer requests for specific products in specific quantities
- Associated with a particular picking station
- Can be fulfilled partially over multiple deliveries

## Robot Actions

Each robot must choose exactly one action per time step:

### 1. Move
- **Description**: Navigate to an adjacent cell
- **Directions**: North (0,1), South (0,-1), East (1,0), West (-1,0)
- **Effect**: Robot position changes by the direction vector
- **Special**: If carrying a shelf, the shelf moves with the robot

### 2. Pickup
- **Description**: Lift a shelf at the current position
- **Preconditions**:
  - Robot is at the same position as a shelf
  - Robot is not already carrying a shelf
- **Effect**: Robot carries the shelf

### 3. Deliver
- **Description**: Transfer products from carried shelf to fulfill an order
- **Preconditions**:
  - Robot is at the picking station for the order
  - Robot is carrying a shelf with the required product
  - Sufficient quantity available on shelf
- **Effect**: 
  - Product quantity on shelf decreases
  - Order quantity decreases

### 4. Putdown
- **Description**: Place the carried shelf at current position
- **Preconditions**:
  - Robot is carrying a shelf
  - Current position is not a highway cell
- **Effect**: Shelf is placed at robot's position, robot no longer carries it

### 5. Idle
- **Description**: Do nothing for this time step
- **Effect**: Robot state remains unchanged

## Constraints

### Safety Constraints

1. **No Collisions**: No two robots can occupy the same cell at the same time
2. **No Position Swapping**: Two robots cannot exchange positions in a single time step
3. **No Shelf Collisions**: No two shelves can occupy the same cell
4. **Movement Validity**: Robots can only move to valid node cells

### Operational Constraints

5. **Highway Restriction**: Shelves cannot be placed on highway cells
6. **Single Shelf Carry**: A robot can carry at most one shelf at a time
7. **Pickup Location**: A robot can only pick up a shelf at its current position
8. **Delivery Location**: Products can only be delivered at the order's designated picking station
9. **Product Availability**: Cannot deliver more products than available on the shelf
10. **Order Requirements**: Cannot deliver more than the order requires

### Goal Constraint

11. **Order Fulfillment**: All orders must be completely fulfilled

## Optimization Objective

**Minimize Makespan**: Minimize the maximum time step at which any delivery action occurs.

This represents the total time to complete all orders and is crucial for:
- Reducing customer wait times
- Increasing warehouse throughput
- Improving operational efficiency

## Input Format

Instances are specified using ASP facts:

```prolog
% Grid cell at position (X,Y)
init(object(node,ID),value(at,pair(X,Y))).

% Highway cell at position (X,Y)
init(object(highway,ID),value(at,pair(X,Y))).

% Robot R initially at position (X,Y)
init(object(robot,R),value(at,pair(X,Y))).

% Shelf S initially at position (X,Y)
init(object(shelf,S),value(at,pair(X,Y))).

% Picking station P at position (X,Y)
init(object(pickingStation,P),value(at,pair(X,Y))).

% Q units of product P on shelf S
init(object(product,P),value(on,pair(S,Q))).

% Order O requires Q units of product P
init(object(order,O),value(line,pair(P,Q))).

% Order O should be fulfilled at picking station P
init(object(order,O),value(pickingStation,P)).
```

## Output Format

Solutions are represented as `occurs/3` predicates:

```prolog
% Robot R performs action at time T
occurs(object(robot,R),move(DX,DY),T).
occurs(object(robot,R),pickup,T).
occurs(object(robot,R),putdown,T).
occurs(object(robot,R),deliver(O,P,Q),T).
```

## Complexity Considerations

The problem complexity increases with:
- Grid size (more possible positions)
- Number of robots (more coordination needed)
- Number of shelves (more resource management)
- Number of orders (more goals to satisfy)
- Obstacle density (highway cells reduce movement options)

Typical solving techniques:
- Answer Set Programming (declarative approach)
- Constraint Programming
- SAT-based planning
- Heuristic search algorithms

## Real-World Applications

This problem models real scenarios in:
- Amazon fulfillment centers (Kiva robots)
- Alibaba smart warehouses
- Ocado automated grocery fulfillment
- Modern distribution centers

## References

1. [ASP Challenge 2019](http://www.mat.unical.it/~dodaro/aspchallenge2019/)
2. Gebser et al., "Multi-shot ASP solving with clingo"
3. Wurman et al., "Coordinating Hundreds of Cooperative Autonomous Vehicles in Warehouses"

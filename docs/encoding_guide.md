# ASP Encoding Guide

This document explains the Answer Set Programming encoding used to solve the automated warehouse problem.

## Table of Contents

1. [Constants and Time](#constants-and-time)
2. [Input Processing](#input-processing)
3. [State Representation](#state-representation)
4. [Action Generation](#action-generation)
5. [Action Effects](#action-effects)
6. [Frame Axioms](#frame-axioms)
7. [Constraints](#constraints)
8. [Goal Specification](#goal-specification)
9. [Optimization](#optimization)

## Constants and Time

```prolog
#const horizon = 20.
time(0..horizon).
step(1..horizon).
```

- **horizon**: Maximum number of time steps for planning
- **time(0..horizon)**: Defines all time points including initial state (0)
- **step(1..horizon)**: Defines time steps where actions occur

## Input Processing

The encoding extracts relevant information from init/2 predicates:

```prolog
% Extract grid nodes
node(X,Y) :- init(object(node,_),value(at,pair(X,Y))).

% Extract special cells
highway(X,Y) :- init(object(highway,_),value(at,pair(X,Y))).
pickingStation(P,X,Y) :- init(object(pickingStation,P),value(at,pair(X,Y))).

% Extract entities
robot(R) :- init(object(robot,R),value(at,_)).
shelf(S) :- init(object(shelf,S),value(at,_)).
product(P) :- init(object(product,P),value(on,_)).
order(O) :- init(object(order,O),value(line,_)).
```

This transforms the input format into convenient predicates for reasoning.

## State Representation

### Initial State (Time 0)

```prolog
% Robot positions
position(robot(R),pair(X,Y),0) :- 
    init(object(robot,R),value(at,pair(X,Y))).

% Shelf positions
position(shelf(S),pair(X,Y),0) :- 
    init(object(shelf,S),value(at,pair(X,Y))).

% Carrying state (initially none)
carries(R,none,0) :- robot(R).

% Product quantities on shelves
on(product(P),shelf(S),Q,0) :- 
    init(object(product,P),value(on,pair(S,Q))).

% Order requirements
orders(order(O),product(P),Q,0) :- 
    init(object(order,O),value(line,pair(P,Q))).
```

## Action Generation

The core choice rule generates exactly one action per robot per time step:

```prolog
1 { 
    move(R,DX,DY,T) : direction(DX,DY);
    pickup(R,T);
    putdown(R,T);
    deliver(R,O,P,Q,T) : order(O), product(P), quantity(Q);
    idle(R,T)
} 1 :- robot(R), step(T).
```

**Explanation:**
- `1 { ... } 1`: Choose exactly 1 from the set
- Each robot R at each time step T must choose one action
- The solver explores all possible action combinations

## Action Effects

### Move Effect

```prolog
% Robot moves
position(robot(R),pair(X+DX,Y+DY),T) :- 
    move(R,DX,DY,T), 
    position(robot(R),pair(X,Y),T-1).

% Carried shelf moves with robot
position(shelf(S),pair(X+DX,Y+DY),T) :- 
    move(R,DX,DY,T), 
    position(robot(R),pair(X,Y),T-1), 
    carries(R,S,T-1), 
    S != none.
```

### Pickup Effect

```prolog
carries(R,S,T) :- 
    pickup(R,T), 
    position(robot(R),pair(X,Y),T-1), 
    position(shelf(S),pair(X,Y),T-1).
```

Robot starts carrying the shelf at its position.

### Putdown Effect

```prolog
carries(R,none,T) :- 
    putdown(R,T), 
    carries(R,S,T-1), 
    S != none.
```

Robot stops carrying any shelf.

### Deliver Effect

```prolog
% Reduce quantity on shelf
on(product(P),shelf(S),Q-Amount,T) :- 
    deliver(R,O,P,Amount,T), 
    carries(R,S,T-1), 
    on(product(P),shelf(S),Q,T-1), 
    Amount <= Q.

% Reduce order requirement
orders(order(O),product(P),Q-Amount,T) :- 
    deliver(R,O,P,Amount,T), 
    orders(order(O),product(P),Q,T-1), 
    Amount <= Q.
```

Both shelf inventory and order requirements are updated.

## Frame Axioms

Frame axioms implement the "law of inertia" - things stay the same unless changed by an action.

### Position Inertia

```prolog
% Robot position persists
position(robot(R),pair(X,Y),T) :- 
    position(robot(R),pair(X,Y),T-1), 
    not moved(R,T), 
    step(T).

moved(R,T) :- move(R,_,_,T).

% Shelf position persists
position(shelf(S),pair(X,Y),T) :- 
    position(shelf(S),pair(X,Y),T-1), 
    not moved_shelf(S,T), 
    step(T).
```

### Carrying State Inertia

```prolog
carries(R,S,T) :- 
    carries(R,S,T-1), 
    not changed_carries(R,T), 
    step(T).

changed_carries(R,T) :- pickup(R,T).
changed_carries(R,T) :- putdown(R,T).
```

### Product Quantities Inertia

```prolog
on(product(P),shelf(S),Q,T) :- 
    on(product(P),shelf(S),Q,T-1), 
    not delivered_from(P,S,T), 
    step(T).

delivered_from(P,S,T) :- 
    deliver(R,_,P,_,T), 
    carries(R,S,T-1).
```

## Constraints

Constraints eliminate invalid action sequences.

### Movement Constraints

```prolog
% Can't move to non-existent cells
:- move(R,DX,DY,T), 
   position(robot(R),pair(X,Y),T-1), 
   not node(X+DX,Y+DY).
```

### Collision Constraints

```prolog
% No robot collisions
:- position(robot(R1),pair(X,Y),T), 
   position(robot(R2),pair(X,Y),T), 
   R1 != R2.

% No position swapping
:- position(robot(R1),pair(X1,Y1),T-1), 
   position(robot(R2),pair(X2,Y2),T-1),
   position(robot(R1),pair(X2,Y2),T), 
   position(robot(R2),pair(X1,Y1),T),
   R1 != R2, 
   |X1-X2| + |Y1-Y2| = 1.
```

### Operational Constraints

```prolog
% Can't putdown on highway
:- putdown(R,T), 
   position(robot(R),pair(X,Y),T-1), 
   highway(X,Y).

% Can only pickup if at shelf location
:- pickup(R,T), 
   position(robot(R),pair(X,Y),T-1), 
   not position(shelf(_),pair(X,Y),T-1).

% Must deliver at correct picking station
:- deliver(R,O,_,_,T), 
   position(robot(R),pair(X,Y),T-1), 
   order_station(O,P), 
   not pickingStation(P,X,Y).
```

## Goal Specification

```prolog
% Order is fulfilled when requirement reaches 0
fulfilled(O,P) :- orders(order(O),product(P),0,T).

% All order lines must be fulfilled
:- init(object(order,O),value(line,pair(P,_))), 
   not fulfilled(O,P).
```

This is a **hard constraint** - plans that don't fulfill all orders are invalid.

## Optimization

```prolog
% Track when actions occur
action(T) :- move(R,_,_,T).
action(T) :- pickup(R,T).
action(T) :- putdown(R,T).
action(T) :- deliver(R,_,_,_,T).

% Find last action time
last_action(T) :- action(T), T = #max { T1 : action(T1) }.

% Minimize makespan
#minimize { T : last_action(T) }.
```

**Optimization Strategy:**
- Clingo finds all valid plans first
- Among valid plans, it prefers those with smaller makespan
- Uses branch-and-bound or similar techniques

## Output Format

```prolog
% Map internal actions to output format
occurs(object(robot,R),move(DX,DY),T) :- move(R,DX,DY,T).
occurs(object(robot,R),pickup,T) :- pickup(R,T).
occurs(object(robot,R),putdown,T) :- putdown(R,T).
occurs(object(robot,R),deliver(O,P,Q),T) :- deliver(R,O,P,Q,T).

% Show only occurs predicates
#show occurs/3.
```

## Advanced Techniques

### Symmetry Breaking

For problems with multiple identical robots, you can add symmetry-breaking constraints:

```prolog
% Robot with lower ID should act first (if applicable)
:- robot(R1), robot(R2), R1 < R2,
   idle(R1,T), not idle(R2,T),
   % Additional conditions...
```

### Heuristics

You can guide the solver using heuristics:

```prolog
% Prefer moving toward goals
#heuristic move(R,DX,DY,T) : closer_to_goal(R,DX,DY,T). [1@1,sign]
```

### Multi-shot Solving

For dynamic scenarios:

```prolog
#program step(t).
% Define actions for time t using parameter
```

## Common Pitfalls

1. **Forgetting Frame Axioms**: Without them, states don't persist
2. **Circular Dependencies**: Be careful with mutual recursion
3. **Incorrect Time Indexing**: Always check T vs T-1 usage
4. **Missing Constraints**: Test edge cases thoroughly
5. **Over-constraining**: Too many constraints may cause UNSAT

## Debugging Tips

1. Start with small instances (2x2 grid, 1 robot)
2. Remove optimization to check satisfiability
3. Use `#show` to display intermediate predicates
4. Check for ground instantiation size
5. Use `--verbose` flag for detailed solving information

## Performance Tuning

```bash
# Increase grounding limits
clingo --verbose=0 -t 4 file.lp

# Use different solving strategies
clingo --configuration=handy file.lp

# Limit optimization rounds
clingo --opt-mode=enum,1 file.lp
```

## References

- [Clingo Documentation](https://potassco.org/clingo/)
- [ASP-Core-2 Standard](https://www.mat.unical.it/aspcomp2013/ASPStandardization)
- [Answer Set Solving in Practice](https://www.morganclaypool.com/doi/abs/10.2200/S00457ED1V01Y201211AIM019)

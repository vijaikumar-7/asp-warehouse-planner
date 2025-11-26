% Automated Warehouse Solution Vijaikumar Meenakshi Nandakumar

%First Define the maximum number of time steps
#const horizon = 20.


time(0..horizon).
step(1..horizon).

% Define quantity range
quantity(1..10).

% vectors
direction(1,0). 
direction(-1,0). 
direction(0,1). 
direction(0,-1).

% Extract information from the input
node(X,Y) :- init(object(node,_),value(at,pair(X,Y))).
highway(X,Y) :- init(object(highway,_),value(at,pair(X,Y))).
pickingStation(P,X,Y) :- init(object(pickingStation,P),value(at,pair(X,Y))).
order_station(O,P) :- init(object(order,O),value(pickingStation,P)).
robot(R) :- init(object(robot,R),value(at,_)).
shelf(S) :- init(object(shelf,S),value(at,_)).
product(P) :- init(object(product,P),value(on,_)).
order(O) :- init(object(order,O),value(line,_)).

%Grid dimensions
max_x(X) :- X = #max{X1 : node(X1,_)}.
max_y(Y) :- Y = #max{Y1 : node(_,Y1)}.

% Initialize positions and states
position(robot(R),pair(X,Y),0) :- init(object(robot,R),value(at,pair(X,Y))).
position(shelf(S),pair(X,Y),0) :- init(object(shelf,S),value(at,pair(X,Y))).
carries(R,none,0) :- robot(R).
on(product(P),shelf(S),Q,0) :- init(object(product,P),value(on,pair(S,Q))).
orders(order(O),product(P),Q,0) :- init(object(order,O),value(line,pair(P,Q))).

%Rules to Generate actions
1 { 
    move(R,DX,DY,T) : direction(DX,DY);
    pickup(R,T);
    putdown(R,T);
    deliver(R,O,P,Q,T) : order(O), product(P), quantity(Q);
    idle(R,T)
} 1 :- robot(R), step(T).

% Effect of move
position(robot(R),pair(X+DX,Y+DY),T) :- move(R,DX,DY,T), position(robot(R),pair(X,Y),T-1).

% Shelf moves with robot
position(shelf(S),pair(X+DX,Y+DY),T) :- move(R,DX,DY,T), position(robot(R),pair(X,Y),T-1), carries(R,S,T-1), S != none.

% Effect of pickup
carries(R,S,T) :- pickup(R,T), position(robot(R),pair(X,Y),T-1), position(shelf(S),pair(X,Y),T-1).

% Effect of putdown
carries(R,none,T) :- putdown(R,T), carries(R,S,T-1), S != none.

% Effect of deliver
on(product(P),shelf(S),Q-Amount,T) :- deliver(R,O,P,Amount,T), carries(R,S,T-1), on(product(P),shelf(S),Q,T-1), Amount <= Q.
orders(order(O),product(P),Q-Amount,T) :- deliver(R,O,P,Amount,T), orders(order(O),product(P),Q,T-1), Amount <= Q.

% Frame axioms for robot positions
position(robot(R),pair(X,Y),T) :- position(robot(R),pair(X,Y),T-1), not moved(R,T), step(T).
moved(R,T) :- move(R,_,_,T).

% Frame axioms for shelf positions
position(shelf(S),pair(X,Y),T) :- position(shelf(S),pair(X,Y),T-1), not moved_shelf(S,T), step(T).
moved_shelf(S,T) :- carries(R,S,T), not carries(R,S,T-1).
moved_shelf(S,T) :- carries(R,S,T-1), not carries(R,S,T).
moved_shelf(S,T) :- carries(R,S,T-1), move(R,_,_,T).

% Frame axioms for carries
carries(R,S,T) :- carries(R,S,T-1), not changed_carries(R,T), step(T).
changed_carries(R,T) :- pickup(R,T).
changed_carries(R,T) :- putdown(R,T).

% Frame axioms for product quantities
on(product(P),shelf(S),Q,T) :- on(product(P),shelf(S),Q,T-1), not delivered_from(P,S,T), step(T).
delivered_from(P,S,T) :- deliver(R,_,P,_,T), carries(R,S,T-1).

% Frame axioms for order quantities
orders(order(O),product(P),Q,T) :- orders(order(O),product(P),Q,T-1), not delivered_to(O,P,T), step(T).
delivered_to(O,P,T) :- deliver(_,O,P,_,T).

% Constraints on robot movement
:- move(R,DX,DY,T), position(robot(R),pair(X,Y),T-1), not node(X+DX,Y+DY).

% No collisions between robots
:- position(robot(R1),pair(X,Y),T), position(robot(R2),pair(X,Y),T), R1 != R2.

% No robots can switch positions
:- position(robot(R1),pair(X1,Y1),T-1), position(robot(R2),pair(X2,Y2),T-1),
   position(robot(R1),pair(X2,Y2),T), position(robot(R2),pair(X1,Y1),T),
   R1 != R2, |X1-X2| + |Y1-Y2| = 1.

% No collisions between shelves
:- position(shelf(S1),pair(X,Y),T), position(shelf(S2),pair(X,Y),T), S1 != S2.

% A robot can't move to a cell with a shelf if already carrying one
:- move(R,DX,DY,T), position(robot(R),pair(X,Y),T-1), carries(R,S,T-1), S != none,
   position(shelf(S2),pair(X+DX,Y+DY),T-1), S != S2.

% A robot can only pickup a shelf at its position
:- pickup(R,T), position(robot(R),pair(X,Y),T-1), not position(shelf(_),pair(X,Y),T-1).

% A robot can't pickup a shelf if already carrying one
:- pickup(R,T), carries(R,S,T-1), S != none.

% A robot can only putdown a shelf if carrying one
:- putdown(R,T), carries(R,none,T-1).

% Can't putdown a shelf on a highway
:- putdown(R,T), position(robot(R),pair(X,Y),T-1), highway(X,Y).

% Robot can only deliver at a picking station
:- deliver(R,O,_,_,T), position(robot(R),pair(X,Y),T-1), 
   order_station(O,P), not pickingStation(P,X,Y).

% Robot can only deliver if carrying a shelf with the product
:- deliver(R,O,P,_,T), carries(R,S,T-1), not on(product(P),shelf(S),_,T-1).

% Can't deliver more than available on shelf
:- deliver(R,O,P,Q,T), carries(R,S,T-1), on(product(P),shelf(S),QS,T-1), Q > QS.

% Can't deliver more than needed for order
:- deliver(R,O,P,Q,T), orders(order(O),product(P),QO,T-1), Q > QO.

% Goal: all orders to be fulfilled
fulfilled(O,P) :- orders(order(O),product(P),0,T).
:- init(object(order,O),value(line,pair(P,_))), not fulfilled(O,P).

% Find the final step where the last action happens
last_action(T) :- action(T), T = #max { T1 : action(T1) }.
action(T) :- move(R,_,_,T).
action(T) :- pickup(R,T).
action(T) :- putdown(R,T).
action(T) :- deliver(R,_,_,_,T).

% Minimize the makespan
#minimize { T : last_action(T) }.

% Output format mapping
occurs(object(robot,R),move(DX,DY),T) :- move(R,DX,DY,T).
occurs(object(robot,R),pickup,T) :- pickup(R,T).
occurs(object(robot,R),putdown,T) :- putdown(R,T).
occurs(object(robot,R),deliver(O,P,Q),T) :- deliver(R,O,P,Q,T).

% Show only the occurs predicates
#show occurs/3.

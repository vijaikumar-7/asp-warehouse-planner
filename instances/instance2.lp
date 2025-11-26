% Instance 2: Medium 7x7 Warehouse
% 2 robots, 3 shelves, 3 orders

% Grid nodes (7x7)
init(object(node,N),value(at,pair(X,Y))) :- X = 1..7, Y = 1..7, N = (Y-1)*7 + X.

% Highway cells (vertical and horizontal lanes)
init(object(highway,1),value(at,pair(4,Y))) :- Y = 1..7.
init(object(highway,2),value(at,pair(X,4))) :- X = 1..7, X != 4.

% Robots
init(object(robot,1),value(at,pair(1,1))).
init(object(robot,2),value(at,pair(7,7))).

% Shelves
init(object(shelf,1),value(at,pair(2,2))).
init(object(shelf,2),value(at,pair(6,2))).
init(object(shelf,3),value(at,pair(2,6))).

% Products on shelves
init(object(product,1),value(on,pair(1,8))).   % Product 1: 8 units on shelf 1
init(object(product,2),value(on,pair(1,5))).   % Product 2: 5 units on shelf 1
init(object(product,3),value(on,pair(2,6))).   % Product 3: 6 units on shelf 2
init(object(product,4),value(on,pair(3,4))).   % Product 4: 4 units on shelf 3

% Picking stations
init(object(pickingStation,1),value(at,pair(1,4))).
init(object(pickingStation,2),value(at,pair(7,4))).

% Orders
init(object(order,1),value(pickingStation,1)).
init(object(order,1),value(line,pair(1,4))).   % 4 units of product 1 at station 1

init(object(order,2),value(pickingStation,2)).
init(object(order,2),value(line,pair(3,3))).   % 3 units of product 3 at station 2

init(object(order,3),value(pickingStation,1)).
init(object(order,3),value(line,pair(2,2))).   % 2 units of product 2 at station 1
init(object(order,3),value(line,pair(4,4))).   % 4 units of product 4 at station 1

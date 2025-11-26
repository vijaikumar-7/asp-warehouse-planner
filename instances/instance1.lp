% Instance 1: Simple 5x5 Warehouse
% 1 robot, 2 shelves, 2 orders

% Grid nodes (5x5)
init(object(node,1),value(at,pair(1,1))).
init(object(node,2),value(at,pair(2,1))).
init(object(node,3),value(at,pair(3,1))).
init(object(node,4),value(at,pair(4,1))).
init(object(node,5),value(at,pair(5,1))).

init(object(node,6),value(at,pair(1,2))).
init(object(node,7),value(at,pair(2,2))).
init(object(node,8),value(at,pair(3,2))).
init(object(node,9),value(at,pair(4,2))).
init(object(node,10),value(at,pair(5,2))).

init(object(node,11),value(at,pair(1,3))).
init(object(node,12),value(at,pair(2,3))).
init(object(node,13),value(at,pair(3,3))).
init(object(node,14),value(at,pair(4,3))).
init(object(node,15),value(at,pair(5,3))).

init(object(node,16),value(at,pair(1,4))).
init(object(node,17),value(at,pair(2,4))).
init(object(node,18),value(at,pair(3,4))).
init(object(node,19),value(at,pair(4,4))).
init(object(node,20),value(at,pair(5,4))).

init(object(node,21),value(at,pair(1,5))).
init(object(node,22),value(at,pair(2,5))).
init(object(node,23),value(at,pair(3,5))).
init(object(node,24),value(at,pair(4,5))).
init(object(node,25),value(at,pair(5,5))).

% Highway cells (central column)
init(object(highway,1),value(at,pair(3,1))).
init(object(highway,2),value(at,pair(3,2))).
init(object(highway,3),value(at,pair(3,3))).
init(object(highway,4),value(at,pair(3,4))).
init(object(highway,5),value(at,pair(3,5))).

% Robot initial position
init(object(robot,1),value(at,pair(1,1))).

% Shelves with products
init(object(shelf,1),value(at,pair(2,2))).
init(object(shelf,2),value(at,pair(4,4))).

% Products on shelves
init(object(product,1),value(on,pair(1,5))).  % 5 units of product 1 on shelf 1
init(object(product,2),value(on,pair(2,3))).  % 3 units of product 2 on shelf 2

% Picking station
init(object(pickingStation,1),value(at,pair(5,3))).

% Orders
init(object(order,1),value(pickingStation,1)).
init(object(order,1),value(line,pair(1,3))).  % Order 1: 3 units of product 1

init(object(order,2),value(pickingStation,1)).
init(object(order,2),value(line,pair(2,2))).  % Order 2: 2 units of product 2

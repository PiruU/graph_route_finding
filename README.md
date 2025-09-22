# Simple Route Finding API

A minimal Python API to represent a directed graph and check if a given sequence of node values exists as a route.

## Usage

```python
from graph_route_finding import Node, Graph

g = Graph()
a = g.add_node(Node("A"))
b = g.add_node(Node("B"))
c = g.add_node(Node("C"))

g.connect(a, b)
g.connect(b, c)

print(g.find_route(["A", "B", "C"]))  # True
print(g.find_route(["A", "C"]))       # False
```

## API

- `Node(value)`: a graph node.  
- `Graph.add_node(node)`: add node, returns its ID.  
- `Graph.connect(a, b)`: connect node `a` -> `b`.  
- `Graph.find_route(path)`: check if a value sequence exists.  

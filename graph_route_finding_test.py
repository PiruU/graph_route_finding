from graph_route_finding import *

g = Graph()

# build nodes
a  = g.add_node(Node('A'))
b  = g.add_node(Node('B'))
c  = g.add_node(Node('C'))
d  = g.add_node(Node('D'))
a2 = g.add_node(Node('A'))

# connect nodes
g.connect(a, b)
g.connect(a, d)
g.connect(b, c)
g.connect(b, d)
g.connect(d, a2)

def test_connectivity_node_a() -> None:
    assert(g.nodes[a].next_nodes == [g.nodes[b], g.nodes[d]])

def test_connectivity_node_b() -> None:
    assert(g.nodes[b].next_nodes == [g.nodes[c], g.nodes[d]])

def test_connectivity_node_d() -> None:
    assert(g.nodes[d].next_nodes == [g.nodes[a2]])

def test_empty_route_is_valid() -> None:
    assert(g.find_route([]) == True)

def test_existsting_route_is_valid() -> None:
    assert(g.find_route(['A', 'B', 'C']) == True)

def test_unexisting_route_is_invalid() -> None:
    assert(g.find_route(['A', 'B', 'C', 'D']) == False)

def test_existing_route_with_different_start_is_valid() -> None:
    assert(g.find_route(['B', 'D', 'A']) == True)

def test_existing_route_with_different_nodes_having_same_value_is_valid() -> None:
    assert(g.find_route(['A', 'B', 'D', 'A']) == True)

def test_existing_single_step_route_is_valid() -> None:
    assert(g.find_route(['B']) == True)

def test_unexisting_single_step_route_is_invalid() -> None:
    assert(g.find_route(['Y']) == False)
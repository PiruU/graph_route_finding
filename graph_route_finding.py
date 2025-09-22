import typing

class Node:
    def __init__(self, value: typing.Any):
        self.value = value
        self.next_nodes = []

class Helpers:
    @staticmethod
    def node_is_path_end(node: Node, path: typing.List[typing.Any]) -> bool:
        return len(path) == 1 and node.value == path[0]

    @staticmethod
    def find_route_from_node(node: Node, path: typing.List[typing.Any]) -> bool:
        if Helpers.node_is_path_end(node, path):
            return True

        for neighbor in node.next_nodes:
            if neighbor.value == path[1]:
                return Helpers.find_route_from_node(neighbor, path[1:])
        return False

class Graph:
    def __init__(self):
        self.nodes = []

    def add_node(self, node: Node) -> int:
        node.id_ = len(self.nodes)
        self.nodes.append(node)
        return node.id_

    def connect(self, a: int, b: int) -> None:
        self.nodes[a].next_nodes.append(self.nodes[b])

    def find_route(self, path: typing.List[typing.Any]) -> bool:
        if not path: return True
        
        starting_nodes = filter(lambda node: node.value == path[0], self.nodes)
        for starting_node in starting_nodes:
            if Helpers.find_route_from_node(starting_node, path):
                return True
        return False
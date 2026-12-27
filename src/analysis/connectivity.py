
from collections import deque


class ConnectivityAnalyzer:

    def __init__(self, network):
        self.network = network

    # Breadth-First Search
    def bfs(self, start_node):

        if start_node not in self.network.adjacency_list:
            return []

        visited = set()
        queue = deque([start_node])
        traversal_order = []

        visited.add(start_node)

        while queue:

            current_node = queue.popleft()
            traversal_order.append(current_node)

            for neighbour in self.network.adjacency_list[current_node]:

                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)

        return traversal_order

    
    # Depth-First Search
    def dfs(self, start_node):

        if start_node not in self.network.adjacency_list:
            return []

        visited = set()
        stack = [start_node]
        traversal_order = []

        while stack:

            current_node = stack.pop()

            if current_node not in visited:

                visited.add(current_node)
                traversal_order.append(current_node)

                for neighbour in reversed(
                    self.network.adjacency_list[current_node]
                ):

                    if neighbour not in visited:
                        stack.append(neighbour)

        return traversal_order

    
    # Check whether one node can reach another
    def is_reachable(self, start_node, target_node):

        if (start_node not in self.network.adjacency_list or
                target_node not in self.network.adjacency_list):
            return False

        if start_node == target_node:
            return True

        visited = set()
        queue = deque([start_node])

        visited.add(start_node)

        while queue:

            current_node = queue.popleft()

            for neighbour in self.network.adjacency_list[current_node]:

                if neighbour == target_node:
                    return True

                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)

        return False

    
    # Find all connected components
    def connected_components(self):

        visited = set()
        components = []

        for node in self.network.adjacency_list:

            if node not in visited:

                component = self.bfs(node)

                components.append(component)

                visited.update(component)

        return components

    
    # Find all isolated nodes
    def find_isolated_nodes(self):

        isolated_nodes = []

        for node in self.network.adjacency_list:

            if self.network.node_degree(node) == 0:
                isolated_nodes.append(node)

        return isolated_nodes

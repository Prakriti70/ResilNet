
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

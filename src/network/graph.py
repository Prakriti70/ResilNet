
class Network:

    def __init__(self):
        self.adjacency_list = {}

    # Add a node
    def add_node(self, node):
        if node not in self.adjacency_list:
            self.adjacency_list[node] = []
            return True
        return False

    # Add an undirected connection
    def add_connection(self, node1, node2):

        if node1 not in self.adjacency_list or node2 not in self.adjacency_list:
            return False

        if node1 == node2:
            return False

        if node2 in self.adjacency_list[node1]:
            return False

        self.adjacency_list[node1].append(node2)
        self.adjacency_list[node2].append(node1)

        return True

    # Remove an undirected connection
    def remove_connection(self, node1, node2):

        if node1 not in self.adjacency_list or node2 not in self.adjacency_list:
            return False

        if node2 not in self.adjacency_list[node1]:
            return False

        self.adjacency_list[node1].remove(node2)
        self.adjacency_list[node2].remove(node1)

        return True

    # Remove a node and all its connections
    def remove_node(self, node):

        if node not in self.adjacency_list:
            return False

        neighbours = self.adjacency_list[node].copy()

        for neighbour in neighbours:
            self.adjacency_list[neighbour].remove(node)

        del self.adjacency_list[node]

        return True

    # Display the network
    def display_network(self):

        if not self.adjacency_list:
            print("The network is empty.")
            return

        for node, neighbours in self.adjacency_list.items():
            print(f"{node} -> {neighbours}")

    # Count the number of nodes
    def count_nodes(self):
        return len(self.adjacency_list)

    # Count the number of undirected connections
    def count_connections(self):

        total_connections = sum(
            len(neighbours)
            for neighbours in self.adjacency_list.values()
        )

        return total_connections // 2

    # Calculate the degree of a node
    def node_degree(self, node):

        if node not in self.adjacency_list:
            return None

        return len(self.adjacency_list[node])


class NetworkMetrics:

    def __init__(self, network):
        self.network = network

    # Calculate the degree of every node
    def degree_distribution(self):

        distribution = {}

        for node in self.network.adjacency_list:

            degree = self.network.node_degree(node)

            distribution[node] = degree

        return distribution

    
    # Calculate average node degree
    def average_degree(self):

        total_degree = sum(
            self.network.node_degree(node)
            for node in self.network.adjacency_list
        )

        number_of_nodes = self.network.count_nodes()

        if number_of_nodes == 0:
            return 0

        return total_degree / number_of_nodes

    
    # Calculate network density
    def network_density(self):

        number_of_nodes = self.network.count_nodes()
        number_of_edges = self.network.count_connections()

        if number_of_nodes < 2:
            return 0

        maximum_edges = number_of_nodes * (number_of_nodes - 1) / 2

        return number_of_edges / maximum_edges

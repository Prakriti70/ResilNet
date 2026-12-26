
from copy import deepcopy


class FailureSimulator:

    def __init__(self, network):
        self.original_network = network
        self.simulated_network = deepcopy(network)

    # Simulate a connection failure
    def fail_connection(self, node1, node2):

        return self.simulated_network.remove_connection(node1, node2)

    # Simulate a node failure
    def fail_node(self, node):

        return self.simulated_network.remove_node(node)

    # Restore the network to its original state
    def reset(self):

        self.simulated_network = deepcopy(self.original_network)

    # Display the simulated network
    def display_simulation(self):

        self.simulated_network.display_network()

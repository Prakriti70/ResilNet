
from src.analysis.network_metrics import NetworkMetrics
from src.analysis.connectivity import ConnectivityAnalyzer
from src.simulation.failure_simulator import FailureSimulator


class FailureAnalyzer:

    def __init__(self, network):
        self.network = network
        self.simulator = FailureSimulator(network)

    # Calculate the current state of a network
    def calculate_metrics(self, network):

        metrics = NetworkMetrics(network)
        connectivity = ConnectivityAnalyzer(network)

        return {
            "node_count": network.count_nodes(),
            "connection_count": network.count_connections(),
            "degree_distribution": metrics.degree_distribution(),
            "average_degree": metrics.average_degree(),
            "network_density": metrics.network_density(),
            "connected_components": len(
                connectivity.connected_components()
            ),
            "isolated_nodes": len(
                connectivity.find_isolated_nodes()
            )
        }
    
    # Compare network metrics before and after a failure
    def analyze_node_failure(self, node):

        before = self.calculate_metrics(self.network)

        success = self.simulator.fail_node(node)

        if not success:
            return None

        after = self.calculate_metrics(
            self.simulator.simulated_network
        )

        return {
            "before": before,
            "after": after
        }

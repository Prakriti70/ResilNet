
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
    
        # Analyze the impact of a node failure
    def analyze_node_failure(self, node):

        self.simulator.reset()

        before = self.calculate_metrics(self.network)

        success = self.simulator.fail_node(node)

        if not success:
            return None

        after = self.calculate_metrics(
            self.simulator.simulated_network
        )

        return {
    "before": before,
    "after": after,
    "percentage_change": self.calculate_percentage_change(
        before, after
    )
}

    # Analyze the impact of a connection failure
    def analyze_connection_failure(self, node1, node2):

        self.simulator.reset()

        before = self.calculate_metrics(self.network)

        success = self.simulator.fail_connection(node1, node2)

        if not success:
            return None

        after = self.calculate_metrics(
            self.simulator.simulated_network
        )

        return {
    "before": before,
    "after": after,
    "percentage_change": self.calculate_percentage_change(
        before, after
    )
}
        # Calculate percentage change in network metrics
    def calculate_percentage_change(self, before, after):

        changes = {}

        for metric in before:

            old_value = before[metric]
            new_value = after[metric]

            # Skip dictionary-based metrics
            if isinstance(old_value, dict):
                continue

            # Avoid division by zero
            if old_value == 0:
                changes[metric] = None
                continue

            percentage = (
                (new_value - old_value) / old_value
            ) * 100

            changes[metric] = round(percentage, 2)

        return changes

        # Calculate percentage change in network metrics
    def calculate_percentage_change(self, before, after):

        changes = {}

        for metric in before:

            old_value = before[metric]
            new_value = after[metric]

            # Skip dictionary-based metrics
            if isinstance(old_value, dict):
                continue

            # Avoid division by zero
            if old_value == 0:
                changes[metric] = None
                continue

            percentage = (
                (new_value - old_value) / old_value
            ) * 100

            changes[metric] = round(percentage, 2)

        return changes
        # Analyze multiple connection failures
    def analyze_multiple_connection_failures(self, connections):

        self.simulator.reset()

        before = self.calculate_metrics(self.network)

        for node1, node2 in connections:

            success = self.simulator.fail_connection(node1, node2)

            if not success:
                self.simulator.reset()
                return None

        after = self.calculate_metrics(
            self.simulator.simulated_network
        )

        return {
            "before": before,
            "after": after,
            "percentage_change": self.calculate_percentage_change(
                before, after
            )
        }

        # Analyze multiple node failures
    def analyze_multiple_node_failures(self, nodes):

        self.simulator.reset()

        before = self.calculate_metrics(self.network)

        for node in nodes:

            success = self.simulator.fail_node(node)

            if not success:
                self.simulator.reset()
                return None

        after = self.calculate_metrics(
            self.simulator.simulated_network
        )

        return {
            "before": before,
            "after": after,
            "percentage_change": self.calculate_percentage_change(
                before, after
            )
        }

        # Analyze combined node and connection failures
    def analyze_combined_failures(self, nodes=None, connections=None):

        self.simulator.reset()

        before = self.calculate_metrics(self.network)

        nodes = nodes or []
        connections = connections or []

        # Apply node failures
        for node in nodes:

            success = self.simulator.fail_node(node)

            if not success:
                self.simulator.reset()
                return None

        # Apply connection failures
        for node1, node2 in connections:

            success = self.simulator.fail_connection(node1, node2)

            if not success:
                self.simulator.reset()
                return None

        after = self.calculate_metrics(
            self.simulator.simulated_network
        )

        return {
            "before": before,
            "after": after,
            "percentage_change": self.calculate_percentage_change(
                before, after
            )
        }

    
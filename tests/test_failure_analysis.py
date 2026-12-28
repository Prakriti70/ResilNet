
from src.network.graph import Network
from src.analysis.failure_analysis import FailureAnalyzer


def test_calculate_metrics():

    network = Network()

    network.add_node("A")
    network.add_node("B")
    network.add_node("C")
    network.add_node("D")

    network.add_connection("A", "B")
    network.add_connection("A", "C")
    network.add_connection("A", "D")
    network.add_connection("B", "C")

    analyzer = FailureAnalyzer(network)

    result = analyzer.calculate_metrics(network)

    assert result["node_count"] == 4
    assert result["connection_count"] == 4

    assert result["degree_distribution"] == {
        "A": 3,
        "B": 2,
        "C": 2,
        "D": 1
    }

    assert result["average_degree"] == 2.0
    assert round(result["network_density"], 2) == 0.67
    assert result["connected_components"] == 1
    assert result["isolated_nodes"] == 0

    print("Metric collection test passed!")


def test_node_failure_analysis():

    network = Network()

    network.add_node("A")
    network.add_node("B")
    network.add_node("C")
    network.add_node("D")

    network.add_connection("A", "B")
    network.add_connection("A", "C")
    network.add_connection("A", "D")
    network.add_connection("B", "C")

    analyzer = FailureAnalyzer(network)

    result = analyzer.analyze_node_failure("A")

    assert result is not None

    before = result["before"]
    after = result["after"]

    # Check original network metrics
    assert before["node_count"] == 4
    assert before["connection_count"] == 4

    # Check metrics after A fails
    assert after["node_count"] == 3
    assert after["connection_count"] == 1
    assert after["connected_components"] == 2
    assert after["isolated_nodes"] == 1

    # Original network must remain unchanged
    assert network.count_nodes() == 4
    assert network.count_connections() == 4

    changes = result["percentage_change"]

    assert changes["node_count"] == -25.0
    assert changes["connection_count"] == -75.0
    assert changes["connected_components"] == 100.0

    print("Node failure analysis test passed!")

def test_connection_failure_analysis():

    network = Network()

    network.add_node("A")
    network.add_node("B")
    network.add_node("C")
    network.add_node("D")

    network.add_connection("A", "B")
    network.add_connection("A", "C")
    network.add_connection("A", "D")
    network.add_connection("B", "C")

    analyzer = FailureAnalyzer(network)

    result = analyzer.analyze_connection_failure("A", "D")

    assert result is not None

    before = result["before"]
    after = result["after"]

    # Check original network metrics
    assert before["node_count"] == 4
    assert before["connection_count"] == 4

    # Check metrics after A-D fails
    assert after["node_count"] == 4
    assert after["connection_count"] == 3
    assert after["connected_components"] == 2
    assert after["isolated_nodes"] == 1

    # Original network must remain unchanged
    assert network.count_nodes() == 4
    assert network.count_connections() == 4

    changes = result["percentage_change"]

    assert changes["node_count"] == 0.0
    assert changes["connection_count"] == -25.0
    assert changes["connected_components"] == 100.0

    print("Connection failure analysis test passed!")

def test_percentage_change():

    analyzer = FailureAnalyzer(Network())

    before = {
        "node_count": 4,
        "connection_count": 4,
        "average_degree": 2.0,
        "network_density": 0.67,
        "connected_components": 1,
        "isolated_nodes": 0
    }

    after = {
        "node_count": 4,
        "connection_count": 3,
        "average_degree": 1.5,
        "network_density": 0.5,
        "connected_components": 2,
        "isolated_nodes": 1
    }

    result = analyzer.calculate_percentage_change(before, after)

    assert result["node_count"] == 0.0
    assert result["connection_count"] == -25.0
    assert result["average_degree"] == -25.0
    assert result["network_density"] == -25.37
    assert result["connected_components"] == 100.0
    assert result["isolated_nodes"] is None

    print("Percentage change test passed!")


def test_invalid_failures():

    network = Network()

    network.add_node("A")
    network.add_node("B")
    network.add_connection("A", "B")

    analyzer = FailureAnalyzer(network)

    # Test failure of a non-existent node
    result = analyzer.analyze_node_failure("X")
    assert result is None

    # Test failure of a non-existent connection
    result = analyzer.analyze_connection_failure("A", "C")
    assert result is None

    # Original network must remain unchanged
    assert network.count_nodes() == 2
    assert network.count_connections() == 1

    print("Invalid failure tests passed!")

if __name__ == "__main__":
    test_calculate_metrics()
    test_node_failure_analysis()
    test_connection_failure_analysis()
    test_percentage_change()
    test_invalid_failures()

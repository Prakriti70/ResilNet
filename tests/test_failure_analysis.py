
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

    print("Node failure analysis test passed!")



if __name__ == "__main__":
    test_calculate_metrics()
    test_node_failure_analysis()

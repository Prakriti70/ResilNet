
from src.network.graph import Network
from src.analysis.network_metrics import NetworkMetrics


def test_degree_distribution():

    network = Network()

    network.add_node("A")
    network.add_node("B")
    network.add_node("C")
    network.add_node("D")
    network.add_node("E")

    network.add_connection("A", "B")
    network.add_connection("A", "C")
    network.add_connection("A", "D")
    network.add_connection("A", "E")

    metrics = NetworkMetrics(network)

    result = metrics.degree_distribution()

    expected = {
        "A": 4,
        "B": 1,
        "C": 1,
        "D": 1,
        "E": 1
    }

    assert result == expected

    print("Degree distribution test passed!")


def test_average_degree():

    network = Network()

    network.add_node("A")
    network.add_node("B")
    network.add_node("C")
    network.add_node("D")
    network.add_node("E")

    network.add_connection("A", "B")
    network.add_connection("A", "C")
    network.add_connection("A", "D")
    network.add_connection("A", "E")

    metrics = NetworkMetrics(network)

    result = metrics.average_degree()

    assert result == 1.6

    print("Average degree test passed!")


def test_network_density():

    network = Network()

    network.add_node("A")
    network.add_node("B")
    network.add_node("C")
    network.add_node("D")
    network.add_node("E")

    network.add_connection("A", "B")
    network.add_connection("A", "C")
    network.add_connection("A", "D")
    network.add_connection("A", "E")

    metrics = NetworkMetrics(network)

    result = metrics.network_density()

    assert result == 0.4

    print("Network density test passed!")




def test_empty_network():

    network = Network()
    metrics = NetworkMetrics(network)

    assert metrics.degree_distribution() == {}
    assert metrics.average_degree() == 0
    assert metrics.network_density() == 0

    print("Empty network test passed!")



if __name__ == "__main__":
    test_degree_distribution()
    test_average_degree()
    test_network_density()
    test_empty_network()
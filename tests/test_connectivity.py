
from src.network.graph import Network
from src.analysis.connectivity import ConnectivityAnalyzer


def test_bfs():

    network = Network()

    network.add_node("A")
    network.add_node("B")
    network.add_node("C")
    network.add_node("D")
    network.add_node("E")

    network.add_connection("A", "B")
    network.add_connection("A", "C")
    network.add_connection("B", "D")
    network.add_connection("C", "E")

    analyzer = ConnectivityAnalyzer(network)

    result = analyzer.bfs("A")

    assert result == ["A", "B", "C", "D", "E"]

    assert analyzer.bfs("X") == []

    print("BFS test passed!")


def test_dfs():

    network = Network()

    network.add_node("A")
    network.add_node("B")
    network.add_node("C")
    network.add_node("D")
    network.add_node("E")

    network.add_connection("A", "B")
    network.add_connection("A", "C")
    network.add_connection("B", "D")
    network.add_connection("C", "E")

    analyzer = ConnectivityAnalyzer(network)

    result = analyzer.dfs("A")

    assert result == ["A", "B", "D", "C", "E"]

    assert analyzer.dfs("X") == []

    print("DFS test passed!")


def test_reachability():

    network = Network()

    network.add_node("A")
    network.add_node("B")
    network.add_node("C")
    network.add_node("D")
    network.add_node("E")
    network.add_node("F")

    network.add_connection("A", "B")
    network.add_connection("A", "C")
    network.add_connection("B", "D")
    network.add_connection("C", "E")

    analyzer = ConnectivityAnalyzer(network)

    assert analyzer.is_reachable("A", "D") is True
    assert analyzer.is_reachable("A", "E") is True
    assert analyzer.is_reachable("D", "E") is True

    assert analyzer.is_reachable("A", "F") is False
    assert analyzer.is_reachable("A", "X") is False
    assert analyzer.is_reachable("A", "A") is True

    print("Reachability test passed!")


def test_connected_components():

    network = Network()

    network.add_node("A")
    network.add_node("B")
    network.add_node("C")
    network.add_node("D")
    network.add_node("E")
    network.add_node("F")

    network.add_connection("A", "B")
    network.add_connection("B", "C")

    network.add_connection("D", "E")

    analyzer = ConnectivityAnalyzer(network)

    result = analyzer.connected_components()

    assert result == [
        ["A", "B", "C"],
        ["D", "E"],
        ["F"]
    ]

    print("Connected components test passed!")


def test_isolated_nodes():

    network = Network()

    network.add_node("A")
    network.add_node("B")
    network.add_node("C")
    network.add_node("D")
    network.add_node("E")

    network.add_connection("A", "B")
    network.add_connection("B", "C")

    network.add_connection("D", "E")

    # Add an isolated node
    network.add_node("F")

    analyzer = ConnectivityAnalyzer(network)

    result = analyzer.find_isolated_nodes()

    assert result == ["F"]

    print("Isolated nodes test passed!")





if __name__ == "__main__":
    test_bfs()
    test_dfs()
    test_reachability()
    test_connected_components()
    test_isolated_nodes()

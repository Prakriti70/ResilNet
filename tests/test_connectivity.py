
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



if __name__ == "__main__":
    test_bfs()
    test_dfs()


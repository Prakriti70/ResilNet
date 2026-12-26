
from src.network.graph import Network


def test_basic_graph_operations():

    network = Network()

    # Test 1: Add nodes
    assert network.add_node("Kathmandu") is True
    assert network.add_node("Pokhara") is True
    assert network.add_node("Biratnagar") is True

    # Duplicate node
    assert network.add_node("Kathmandu") is False

    assert network.count_nodes() == 3

    # Test 2: Add connections
    assert network.add_connection("Kathmandu", "Pokhara") is True
    assert network.add_connection("Kathmandu", "Biratnagar") is True
    assert network.add_connection("Pokhara", "Biratnagar") is True

    # Duplicate, self and missing-node connections
    assert network.add_connection("Kathmandu", "Pokhara") is False
    assert network.add_connection("Kathmandu", "Kathmandu") is False
    assert network.add_connection("Kathmandu", "Butwal") is False

    assert network.count_connections() == 3

    # Test 3: Node degree
    assert network.node_degree("Kathmandu") == 2
    assert network.node_degree("Pokhara") == 2
    assert network.node_degree("Biratnagar") == 2
    assert network.node_degree("Butwal") is None

    # Test 4: Remove connection
    assert network.remove_connection("Kathmandu", "Pokhara") is True
    assert network.remove_connection("Kathmandu", "Pokhara") is False

    assert network.count_connections() == 2
    assert network.node_degree("Kathmandu") == 1

    # Test 5: Remove node
    assert network.remove_node("Kathmandu") is True

    assert "Kathmandu" not in network.adjacency_list
    assert "Kathmandu" not in network.adjacency_list["Pokhara"]
    assert "Kathmandu" not in network.adjacency_list["Biratnagar"]

    assert network.count_nodes() == 2
    assert network.count_connections() == 1

    # Try removing a nonexistent node
    assert network.remove_node("Kathmandu") is False

    # Test 6: Display network
    print("\nFinal network:")
    network.display_network()

    print("\nAll graph operation tests passed!")


if __name__ == "__main__":
    test_basic_graph_operations()

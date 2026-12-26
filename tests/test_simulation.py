
from src.network.graph import Network
from src.simulation.failure_simulator import FailureSimulator


def test_failure_simulation():

    # Create the original network
    network = Network()

    network.add_node("Kathmandu")
    network.add_node("Pokhara")
    network.add_node("Biratnagar")

    network.add_connection("Kathmandu", "Pokhara")
    network.add_connection("Kathmandu", "Biratnagar")
    network.add_connection("Pokhara", "Biratnagar")

    # Create simulator
    simulator = FailureSimulator(network)

    # Test 1: Connection failure
    assert simulator.fail_connection("Kathmandu", "Pokhara") is True

    assert "Pokhara" not in simulator.simulated_network.adjacency_list["Kathmandu"]
    assert "Kathmandu" not in simulator.simulated_network.adjacency_list["Pokhara"]

    # Original network should remain unchanged
    assert "Pokhara" in network.adjacency_list["Kathmandu"]

    print("Test 1 passed: Connection failure")

    # Test 2: Reset simulation
    simulator.reset()

    assert simulator.simulated_network.count_connections() == 3

    print("Test 2 passed: Network reset")

    # Test 3: Node failure
    assert simulator.fail_node("Kathmandu") is True

    assert "Kathmandu" not in simulator.simulated_network.adjacency_list

    assert "Kathmandu" not in simulator.simulated_network.adjacency_list["Pokhara"]
    assert "Kathmandu" not in simulator.simulated_network.adjacency_list["Biratnagar"]

    # Original network should remain unchanged
    assert "Kathmandu" in network.adjacency_list

    print("Test 3 passed: Node failure")

    # Test 4: Invalid connection failure
    assert simulator.fail_connection("Kathmandu", "Pokhara") is False

    print("Test 4 passed: Invalid connection failure")

    # Test 5: Invalid node failure
    assert simulator.fail_node("Kathmandu") is False

    print("Test 5 passed: Invalid node failure")

    # Test 6: Reset after node failure
    simulator.reset()

    assert simulator.simulated_network.count_nodes() == 3
    assert simulator.simulated_network.count_connections() == 3

    print("Test 6 passed: Reset after node failure")

    print("\nAll failure simulation tests passed!")


if __name__ == "__main__":
    test_failure_simulation()

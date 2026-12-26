from src.network.graph import Network

network = Network()

network.add_node("Kathmandu")
network.add_node("Pokhara")

print("After adding nodes:")
print(network.adjacency_list)

result = network.add_connection("Kathmandu", "Pokhara")

print("\nConnection added:", result)
print("After adding connection:")
print(network.adjacency_list)

print("\nTrying duplicate connection:")
print(network.add_connection("Kathmandu", "Pokhara"))

print("\nTrying self-connection:")
print(network.add_connection("Kathmandu", "Kathmandu"))

print("\nTrying connection with a missing node:")
print(network.add_connection("Kathmandu", "Biratnagar"))
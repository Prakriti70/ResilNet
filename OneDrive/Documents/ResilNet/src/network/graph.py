class Network:

    def __init__(self):
        self.adjacency_list = {}

    def add_node(self, node):
        if node not in self.adjacency_list:
            self.adjacency_list[node] = []

    def add_connection(self, node1, node2):

        if node1 not in self.adjacency_list or node2 not in self.adjacency_list:
            return False

        if node1 == node2:
            return False

        if node2  in self.adjacency_list[node1]:
            return False

        self.adjacency_list[node1].append(node2)
        self.adjacency_list[node2].append(node1)

        return True

    def remove_connection(self, node1, node2):
        if node1 not in self.adjacency_list or node2 not in self.adjacency_list:
            return False

        if node2 not in self.adjacency_list[node1]:
            return False

        self.adjacency_list[node1].remove(node2)
        self.adjacency_list[node2].remove(node1)

        return True
    


    
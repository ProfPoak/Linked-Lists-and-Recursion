from helpers import sum, reverse_list, search

class Node:
    """
    A Node class to store integer data and a reference to the next node.
    """

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:

    def __init__(self):
        self.head = None

    def insert_at_front(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        
        current.next = new_node
            

    def recursive_sum(self):
        return sum(self.head)


    def recursive_reverse(self):
        self.head = reverse_list(None, self.head)

    def recursive_search(self, target):
        return search(self.head, target)

    def display(self):
        current = self.head
        values = []
        while current:
            values.append(str(current.data))
            current = current.next
        
        values.append("None")
        formatted_values = " -> ".join(values)
        print(formatted_values)    

        


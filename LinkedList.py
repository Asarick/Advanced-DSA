class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

node1 = Node(14)
node2 = Node(22)
node3 = Node(27)
node1.next = node2
node2.next = node3

current = node1
while current:
    print(current.data)
    current = current.next

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements) + " -> None")

    def search(self, data):
        current = self.head
        position = 0
        while current:
            if current.data == data:
                print(f"{data} has been found at position {position}.")
                return True
            current = current.next
            position += 1
        print(f"{data} has not been found in the list.")
        return False



my_list = LinkedList()
my_list.append(14) 
my_list.append(22)
my_list.append(27)

my_list.display()
my_list.search(22)
my_list.search(36)

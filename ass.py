# Node and LinkedList classes
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at the beginning
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Insert at the end
    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    # Delete a node by key
    def delete_node(self, key):
        current = self.head
        prev = None

        # If head node holds the key
        if current is not None and current.data == key:
            self.head = current.next
            current = None
            return

        # Search for the key
        while current is not None and current.data != key:
            prev = current
            current = current.next

        if current is None:
            print(f"Node with data {key} not found.")
            return

        prev.next = current.next
        current = None

    # Display the list
    def display_list(self):
        current = self.head
        if current is None:
            print("The linked list is empty.")
            return
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")


# ------------------------------
# Test the LinkedList
# ------------------------------
ll = LinkedList()

# Insert 5 values
ll.insert_at_end(10)
ll.insert_at_beginning(5)
ll.insert_at_end(20)
ll.insert_at_end(30)
ll.insert_at_beginning(2)

print("Linked List after inserting 5 values:")
ll.display_list()

# Delete one value
ll.delete_node(20)

print("\nLinked List after deleting 20:")
ll.display_list()

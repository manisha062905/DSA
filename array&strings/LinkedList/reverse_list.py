class Node:
    def __init__(self,data):
        self.node = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head=None

    def append(self,data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current=current.next
        current.next=new_node

    def display(self):
        current = self.head
        while current:
            print(current.node,end="->")
            current = current.next

        print(None)

    def reverse(self):
        prev = None
        current =self.head
        while current:
            next_node = current.next#stoore next
            current.next = prev#reverse pointer
            prev = current#forward prev
            current = next_node#forward currennt
        self.head = prev

ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)

ll.display()       # Output: 10 → 20 → 30 → None
ll.reverse()
ll.display()



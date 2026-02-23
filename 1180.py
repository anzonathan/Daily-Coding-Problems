"""
This problem was asked by Google.

Given the head of a singly linked list, swap every two nodes and return its head.

For example, given 1 -> 2 -> 3 -> 4, return 2 -> 1 -> 4 -> 3.

"""


#define Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

#Class to handle linked list as a single object
class LinkedList:
    count = 0

    def __init__(self):
        self.head = None

    def append(self, data):
        newNode = Node(data)
        LinkedList.count +=1

        if not self.head:
            self.head = newNode
            return
        
        current = self.head
        while current.next:
            current = current.next

        current.next = newNode

#Function to traverse list
def traverse(List):
    while List.head:
        print(List.head.data)
        List.head = List.head.next


list = LinkedList()

# Sample Data
list.append(2)
list.append(4)
list.append(6)
list.append(9)
list.append(10)
list.append(11)

#Function to swap 
def swap(List):

    swapped = LinkedList()
    while List.head and List.head.next:


            swapped.append(List.head.next.data)
            swapped.append(List.head.data)
            List.head = List.head.next.next
 
    if List.head:
        swapped.append(List.head.data)

    return swapped

traverse(swap(list))

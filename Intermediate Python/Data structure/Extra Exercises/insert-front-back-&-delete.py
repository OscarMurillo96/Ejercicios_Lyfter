"""Cree una clase LinkedList con los métodos:
    - insert_front(data): Inserta al inicio
    - insert_back(data): Inserta al final
    - delete(data): Elimina el primer nodo con el valor dado
    - print_all() """

class Node:
    data: str
    next: "Node"


    def __init__(self, data, next = None):
        self.data = data
        self.next = next


class LinkedList:
    head: Node

    #Initialization of the head attribute
    def __init__(self, head = None):
        self.head = head


    def insert_front(self, data):
        #Creates the node
        new_node = Node(data)
        ##Connects the new node to the current head
        new_node.next = self.head
        #Moves the head to the new node
        self.head = new_node


    def insert_back(self, data):
        #Creates the node
        new_node = Node(data)
        #Checks if the list has nodes
        if self.head is None:
            #Makes the new node the head and only node
            self.head = new_node
            #Ends the method so that the loop is not executed.
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node


    def delete(self, data):
        if self.head is None:
            #The function ends
            return
        #If the head data equals data
        elif self.head.data == data:
            self.head = self.head.next
            return
        #Previous node initialized in None
        previous = None
        #Positions the loop in the head
        current = self.head
        #While current is not None and its data is not the value we are looking for
        while current is not None and current.data != data:
            #The previous node receives the current node
            previous = current
            #The current node is the next node
            current = current.next
        #If the current node is None
        if current is None:
            #The function ends
            return
        else:
            #Jumps over the node
            previous.next = current.next


    def print_all(self):
        #If the head is None
        if self.head is None:
            print("List is empty!")
            return
        #Defines a variable that points to the head node
        current = self.head
        #Repeats the code while current holds a node; it stops when it reaches None
        while current:
            #Prints the data of the current node, and end="" prevents the line jump
            print(current.data, end = "")
            #Ask if the current node has next, and if it is None means that's the last node
            if not current.next is None:
                #Prints the arrow without the line jump only if there's a node after
                print(" -> ", end="")
            #Advance to the next node, so the next while turn works with that node
            current = current.next
        print()



ll = LinkedList()
#Printing results
ll.print_all()

#Testing insertion
ll.insert_front(10)
ll.insert_front(20)
ll.insert_back(30)
#Printing results
ll.print_all()

#Testing deletion
ll.delete(20)
#Printing results
ll.print_all()
"""Lista doblemente enlazada
Requisitos:
- Cada nodo debe tener referencia al siguiente y al anterior
- Métodos: 
        - append(data): Agrega al final
        - prepend(data): Agrega al inicio
        - delete(data): Elimina el primer nodo con ese valor
        - print_forward() y print_backward(): Imprime en ambas direcciones"""

class Node:
    data: str
    next: "Node"
    prev: "Node"

    #Constructor
    def __init__(self, data, next = None, prev = None):
        #Saves the data in the node
        self.data = data
        #Saves the reference to the next node
        self.next = next
        #Saves the reference of the previous node
        self.prev = prev


class DoublyLinkedList:


    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0


    def append(self, data):
        #Creates the node
        new_node = Node(data)
        #Checks if the list is empty
        if self.tail is None:
            #Leaves the node as first and last
            self.head = self.tail = new_node
        else:
            #Connects the last node forward with the new node
            self.tail.next = new_node
            #Connects the new node backward to the current last node
            new_node.prev = self.tail
            #Moves the tail to the new node
            self.tail = new_node
        self.size += 1


    def prepend(self, data):
        #Creates the node
        new_node = Node(data)
        #Checks if the list is empty
        if self.head is None:
            #Leaves the node as first and last
            self.head = self.tail = new_node
        else:
            #Connects the current first node backward to the new node
            self.head.prev = new_node
            #Connects the new node forward to the current last node
            new_node.next = self.head
            #Moves the head to the new node
            self.head = new_node
        self.size += 1


    def print_forward(self):
        #If the head is None
        if self.head is None:
            print("List is empty!")
            return
        #Defines a variable that points to the head node
        current = self.head
        while current:
            #Prints the data of the current node, and end="" prevents the line jump
            print(current.data, end = "")
            #Ask if the current node has next, and if it is None means that's the last node
            if current.next is not None:
                #Prints the arrow without the line jump only if there's a node after
                print(" -> ", end = "")
            #Advance to the next node, so the next while turn works with that node
            current = current.next
        print()


    def print_backward(self):
        #If the tail is None
        if self.tail is None:
            print("List is empty!")
            return
        #Defines a variable that points to the tail node
        current = self.tail
        while current:
            #Prints the data of the current node, and end="" prevents the line jump
            print(current.data, end = "")
            #Ask if the current node has previous, and if it is None means that's the last node
            if current.prev is not None:
                print(" -> ", end = "")
            #Advance to the previous node, so the next while turn works with that node
            current = current.prev
        print()


    def delete(self, data):
        #Positions the current node on self.head
        current = self.head
        #Move forward until finding the value or reaching the end of the list
        while current is not None and current.data != data:
            current = current.next
        #The value is not in the list, so there's nothing to delete
        if current is None:
            return
        #Only one node in the list: it's both head and tail, so the list becomes empty.
        if current is self.head and current is self.tail:
            self.head = None
            self.tail = None
        #If the node to delete is the head, head moves to the next node
        elif current is self.head:
            self.head = current.next
            #The new first node has nothing before it
            self.head.prev = None
        #If the node to delete is the tail, tail moves to the previous node
        elif current is self.tail:
            self.tail = current.prev
            #The new last node has nothing after it
            self.tail.next = None
        #If the node to delete is the middle, connect its neighbors to each other
        else:
            #The previous node jumps over the current and points to the next one
            current.prev.next = current.next
            #The next node jumps over the current and points to the previous one
            current.next.prev = current.prev
        #The list size decreases by 1
        self.size -= 1


dll = DoublyLinkedList()
#Inserting nodes
dll.append("A")
dll.append("B")
dll.append("C")
dll.print_forward()
dll.print_backward()
print("Size: ", dll.size, "\n")

#Inserting a node in the front
dll.prepend("X")
dll.print_forward()
dll.print_backward()
print("Size: ", dll.size, "\n")

#Deleting the middle node
dll.delete("B")
dll.print_forward()
dll.print_backward()
print("Size: ", dll.size, "\n")
""" Cree una estructura que represente una cola básica (Queue) con objetos enlazados
    - enqueue(data): agrega un nodo al final
    - dequeue(): elimina y retorna el nodo del inicio
    - print_all(): imprime todos los elementos de la cola en orden """

#Basic structure to create nodes.
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.back = None
        self.length = 0

    #This function adds a node in the back
    def enqueue(self, data):
        new_node = Node(data)
        if self.front is None:
            #If the front is empty, the new node is front and back simultaneously
            self.front = self.back = new_node
        else:
            #Points the current last node to the new node
            self.back.next = new_node
            #The new back or tail is the new node
            self.back = new_node
        #Adds 1 to the length
        self.length += 1

    #This function removes nodes
    def dequeue(self):
        #If the isEmpty function is true
        if self.isEmpty():
            #Return the message
            return None
        #A temporary node will take the new front
        temp = self.front
        #The new front will be the next node of the one that is leaving
        self.front = temp.next
        #The length will be reduced by 1
        self.length -= 1
        if self.front is None:
            self.back = None
        return temp.data

    
    def peek(self):
        if self.isEmpty():
            return "Queue is empty!"
        #Returns the front node data
        return self.front.data


    def isEmpty(self):
        #Returns True when length is 0
        return self.length == 0

    #Determines the queue size
    def size(self):
        return self.length

    #Prints the structure
    def print_all(self):
        temp = self.front
        #If the isEmpty function is called, print the message and return the function
        if self.isEmpty():
            print("Queue is empty!")
            return
        while temp:
            print(temp.data, end="")
            if not temp.next == None:
                print(" -> ", end ="")
            temp = temp.next
        print()

#Saves the Queue class in a variable
my_queue = Queue()

#Calls the enqueue function
my_queue.enqueue("A")
my_queue.enqueue("B")
my_queue.enqueue("C")

print("Queue: ", end = "")
my_queue.print_all()
print("Peek:", my_queue.peek())
print("Dequeue:",my_queue.dequeue())
print("Queue after dequeue: ", end = "")
my_queue.print_all()
print("isEmpty:", my_queue.isEmpty())
print("Size:", my_queue.size())
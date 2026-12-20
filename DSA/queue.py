class Node:
    def __init__(self,data):
        self.data = data
        self.nextt = None

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self,newNode):
        if self.front == None:
            self.front = self.rear = newNode
        else:
            self.rear.nextt = newNode
            self.rear = newNode

    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
        else:
            temp = self.front
            print("\nDeleted element",temp.data)
            self.front = self.front.nextt
            if self.front is None:
                self.rear is None

    def display(self):
        temp = self.front
        print("Queue contains:")
        while temp!=None:
            print(temp.data,end = " ")
            temp = temp.nextt

q1 = Queue()
q1.enqueue(Node(10))
q1.enqueue(Node(20))
q1.enqueue(Node(54))
q1.enqueue(Node(25))
q1.enqueue(Node(45))
q1.enqueue(Node(75))
q1.display()
q1.dequeue()
q1.display()
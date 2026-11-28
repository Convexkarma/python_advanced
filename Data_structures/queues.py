class Queue():
    
    def __init__(self,q_size):
        self.q_size = q_size
        self.head = -1 
        self.tail = -1
        self.queue = [None] * q_size

    def enqueue(self,data):
        if (self.tail == self.q_size - 1):
            print("WOOPS!! Queue is full")
        
        elif (self.head == -1):
            self.tail = 0
            self.head = 0
            self.queue[self.tail]=data
        
        else:
            self.tail += 1
            self.queue[self.tail] = data

    def dequeue(self):
        if (self.head==-1):
            print("WOOPS!! Queue is empty")
        
        elif (self.head == self.tail):
            temp = self.queue[self.head]
            self.head  = -1
            self.tail = -1 
            return temp
        else:
            temp = self.queue[self.head]
            self.head += 1
            return temp

    def printQueue(self):
        if (self.head == -1):
            print("WOops!! empty shiii")

        else:
           for i in range(self.head, self.tail + 1):
                print(self.queue[i], end=" ")
        print()

hello = Queue(3)
hello.enqueue(6)
hello.enqueue(6)
hello.enqueue(6)

hello.dequeue()
hello.dequeue()
hello.dequeue()
hello.printQueue()








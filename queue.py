class Queue:
    def __init__(self,n):
        self.queue = []
        self.n = n

    def size(self):
        return len(self.queue)

    def enqueue(self,k):
        if self.size() < self.n:
            self.queue.append(k)
        else:
            print("Queue Overflow")

    def dequeue(self):
        if self.size() > 0:
            self.queue.pop(0)
        else:
            print("Queue Underflow")

    def front(self):
        return self.queue[0]

    def rear(self):
        return self.queue[-1]

    def display(self):
        print(self.queue)

q = Queue(10)
q.enqueue(9)
q.enqueue(2)
q.enqueue(8)
q.enqueue(8)
q.enqueue(3)
q.enqueue(3)
q.enqueue(21)
q.enqueue(12)
q.enqueue(98)
q.enqueue(10)
q.display()
print(q.front())
print(q.rear())
q.dequeue()
q.display()
print(q.front())
print(q.rear())

q.enqueue(12)
q.display()

a = Queue(5)
a.enqueue(9)
a.enqueue(6)
a.dequeue()
a.display()
a.dequeue()
a.display()
a.dequeue()

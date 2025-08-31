
      # QUEUE.

class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, val):
        self.queue.append(val)

    def dequeue(self):
        return self.queue.pop(0) if self.queue else None

    def display(self):
        print("Queue:", self.queue)

# Example
q = Queue()
q.enqueue(1)
q.enqueue(2)
q.display()
print("Dequeued:", q.dequeue())

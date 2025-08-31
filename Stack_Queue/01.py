
       # STACK.

class Stack:
    def __init__(self):
        self.stack = []

    def push(self, val):
        self.stack.append(val)

    def pop(self):
        return self.stack.pop() if self.stack else None

    def peek(self):
        return self.stack[-1] if self.stack else None

    def display(self):
        print("Stack:", self.stack)

# Example
s = Stack()
s.push(10)
s.push(20)
s.display()
print("Popped:", s.pop())
print("Top:", s.peek())

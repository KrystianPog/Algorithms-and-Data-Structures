# lista 3 zadnanie 9

from lista_3 import Queue

class Empty(Exception):
    pass

class Stack():
    def __init__(self):
        self.q = Queue()

    def __len__(self):
        return len(self.q)

    def is_empty(self):
        return len(self.q)==0

    # Złożoność O(1)*
    def push(self,e):
        self.q.enqueue(e)

    # Złożoność O(n)*
    def top(self):
        if self.is_empty():
            raise Empty('Stack is empty')
        lst = []
        for _ in range(len(self.q)-1):
            lst.append(self.q.dequeue())
        val = self.q.dequeue()
        for i in lst:
            self.q.enqueue(i)
        self.q.enqueue(val)
        return val

    # Złożoność O(n)*
    def pop(self):
        if self.is_empty():
            raise Empty('Stack is empty')
        lst = []
        for _ in range(len(self.q)-1):
            lst.append(self.q.dequeue())
        val = self.q.dequeue()
        for i in lst:
            self.q.enqueue(i)
        return val

if __name__ == '__main__':
    s = Stack()
    s.push(1)
    s.push(2)
    s.push(3)

 
    print(f'Current size: {len(s)}')
    print(f'1-st element: {s.top()}')
    s.pop()
    print(f'1-st element after pop: {s.top()}')
    s.pop()
    print(f'1-st element after another pop: {s.top()}')
    s.pop()
    print(f'Current size after poping: {len(s)}')

    s.push(3)
    print(f'Current size after pushing one element: {len(s)}')
# lista 3 zadanie 10

from lista_3 import Stack

class Queue():
    def __init__(self):
        self.s1 = Stack()
        self.s2 = Stack()

    def enqueue(self,e):
        while len(self.s1) != 0:
            self.s2.push(self.s1.top())
            self.s1.pop()

        self.s1.push(e)

        while len(self.s2) != 0:
            self.s1.push(self.s2.top())
            self.s2.pop()

    def dequeue(self):
        if len(self.s1) == 0:
            print("Queue is Empty")

        e = self.s1.top()
        self.s1.pop()
        return e

if __name__ == '__main__':
    a = Queue()
    a.enqueue(1)
    a.enqueue(2)
    a.enqueue(3)
 
    print('Elements in queue in order:')
    print(a.dequeue())
    print(a.dequeue())
    print(a.dequeue())

    print('Repeted adding of 5 to empty queue and removing it:')
    a.enqueue(5)
    print(a.dequeue())
# lista 3 zadanie 5

class Empty(Exception):
    pass

class Queue:
    
    def __init__(self):
        self._data = [None]
        self._size = 0
        self._front = 0
        
    def __len__(self):
        return self._size
    
    def is_empty(self):
        return self._size == 0
    
    def first(self):
        if self.is_empty():
            raise Empty('Queue is empty')
        return self._data[self._front]
    
    def dequeue(self):
        if self.is_empty():
            raise Empty('Queue is empty')
        value = self._data[self._front]
        self._data[self._front] = None
        self._front = (self._front+1)%len(self._data)
        self._size -= 1
        if 2*self._size == len(self._data):
            self._resize(self._size)
        return value
    
    def enqueue(self,e):
        if self._size == len(self._data):
            self._resize(2*len(self._data))
        avail = (self._front + self._size)%len(self._data)
        self._data[avail] = e
        self._size += 1
        
    def _resize(self,cap):
        old = self._data
        self._data = [None]*cap
        walk = self._front
        for k in range(self._size): #only existing elements
            self._data[k] = old[walk]
            walk = (1 + walk)%len(old)
        self._front = 0

if __name__ == '__main__':
    a = Queue()
    print('Zwiększanie rozmiaru kolejki w pamięci:')
    for i in range(9):
        a.enqueue(i+1)
        print(f'Kolejka po dodaniu {i+1}: {a._data}')
    print('\nZmniejszanie rozmiaru kolejki w pamięci:')
    for i in range(5):
        a.dequeue()
        print(f'Kolejka po usunięciu elementu: {a._data}')
    print('\nZwiększanie rozmiaru kolejki w pamięci ponownie:')
    for i in range(5):
        a.enqueue(i+6)
        print(f'Kolejka po dodaniu {i+6}: {a._data}')
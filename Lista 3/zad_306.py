# lista 3 zadanie 6

class Empty(Exception):
    pass

class Deque:
    DEFAULT_CAPACITY = 10
    
    def __init__(self):
        self._data = [None]*Deque.DEFAULT_CAPACITY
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
        
    def _resize(self,cap):
        old = self._data
        self._data = [None]*cap
        walk = self._front
        for k in range(self._size): #only existing elements
            self._data[k] = old[walk]
            walk = (1 + walk)%len(old)
        self._front = 0

    # Added methods below:

    def __getitem__(self, k):
        if self._size - 1 < k:
            raise IndexError("Index doesn't exist")
        return self._data[(self._front + k)%len(self._data)]

    def __repr__(self):
        lst = []
        for i in range(self._size):
            lst.append(self._data[(self._front + i)%len(self._data)])
        return str(lst)

    def add_first(self,e):
        if self._size == len(self._data):
            self._resize(2*len(self._data))
        val = self._data.pop()
        self._data.insert(0, val)
        self._data[self._front] = e
        self._size +=1

    def add_last(self,e):
        if self._size == len(self._data):
            self._resize(2*len(self._data))
        avail = (self._front + self._size)%len(self._data)
        self._data[avail] = e
        self._size += 1

    def delete_first(self):
        if self.is_empty():
            raise Empty('Queue is empty')
        value = self._data[self._front]
        self._data[self._front] = None
        self._front = (self._front+1)%len(self._data)
        self._size -= 1
        return value

    def delete_last(self):
        if self.is_empty():
            raise Empty('Queue is empty')
        value = self._data[(self._front + self._size-1)%len(self._data)]
        self._data[(self._front + self._size-1)%len(self._data)] = None
        self._size -= 1
        return value

if __name__ == '__main__':
    a = Deque()
    print('Sprawdzanie metody add_first():')
    for i in range(3):
        a.add_first(i+4)
        print(f'Kolejka po dodaniu {i+4} na początku: {a}')
    print('\nSprawdzanie metody add_last():')
    for i in range(3):
        a.add_last(i+1)
        print(f'Kolejka po dodaniu {i+1} na końcu: {a}')
    print('\nSprawdzanie metody delete_first():')
    for i in range(3):
        a.delete_first()
        print(f'Kolejka po usunięciu elementu z początku: {a}')
    print('\nSprawdzanie metody delete_last():')
    for i in range(3):
        a.delete_last()
        print(f'Kolejka po usunięciu elementu z końca: {a}')
    print('\nSprawdzanie przypadków granicznych:')
    a.add_first(1)
    print(f'Pusta kolejka po dodaniu 1 na początku: {a}')
    a.delete_first()
    print(f'Kolejka po usunięciu ostatniego elementu z początku: {a}')
    a.add_last(1)
    print(f'Pusta kolejka po dodaniu 1 na końcu: {a}')
    a.delete_last()
    print(f'Kolejka po usunięciu ostatniego elementu z końca: {a}')
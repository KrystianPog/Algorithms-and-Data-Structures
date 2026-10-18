# lista 3 zadanie 1

import ctypes

class DynamicArray:
    
    def __init__(self):
        """A constructor of an array"""
        self._n = 0 #number of elements
        self._capacity = 1 #size of an array
        self._A = self._make_array(self._capacity) #the array

        
    def __len__(self):
        """Method of calculating the lenght on an array"""
        return self._n
    
    def __getitem__(self,k):
        """Method of accessing specific element of the list"""
        if not 0 <= k < self._n:
            raise IndexError('invalid index')
        return self._A[k]
    
    def append(self,obj):
        """Adding a value to the array"""
        if self._n == self._capacity:
            self._resize(2*self._capacity)
        self._A[self._n] = obj
        self._n += 1
        
    def _resize(self,c):
        """Changing the size of an array"""
        B = self._make_array(c)
        for k in range(self._n):
            B[k] = self._A[k]
        self._A = B
        self._capacity = c
        
    def _make_array(self,c):
        """A way to make an array"""
        return (c*ctypes.py_object)()

    def insert(self,k,value):
        """Inserting a specific value on a specified index k (indexing from 0)"""
        if self._n-1 < k:
            raise IndexError('invalid index')
        self.append(self._A[self._n-1])
        for i in range(self._n-k-1):
            self._A[self._n-(i+1)] = self._A[self._n-(i+2)]
        self._A[k] = value

    def remove(self,value):
        """Removes all specified values from the array"""
        a = 0
        for i in range(self._n):
            if self._A[i] != value:
                self._A[a] = self._A[i]
                a += 1
        self._n = a

    def expand(self,seq):
        """Adding elements to an array on an element by element basis"""
        for i in seq:
            self.append(i)

    def __str__(self):
        """Method of representing the array in string form"""
        if self._n == 0:
            return '[]'
        values = '['
        for i in range(self._n -1):
            values += f'{self._A[i]}, '
        values += f'{self._A[self._n - 1]}]'
        return str(values)

if __name__ == '__main__':
    G = DynamicArray()
    G.expand([7])
    print(f'Expanding Array with a list with one element: {str(G)}')
    G.expand([0,0,2,0,0,5,0,0,0,0,7,0])
    print(f'Expanding Array with a list: {str(G)}')
    G.insert(6,1)
    print(f'After inserting 1 in 7-th place: {str(G)}')
    G.remove(0)
    print(f"After removing 0's: {str(G)}")
    G.remove(7)
    print(f"After removing 7's: {str(G)}")
    G.insert(0, 2)
    print(f'After inserting 2 in 1-st place: {str(G)}')
    G.insert(3, 2)
    print(f'After inserting 2 in last place: {str(G)}')
    G.remove(2)
    print(f"After removing 2's: {str(G)}")
    G.remove(5)
    print(f"After removing 5's: {str(G)}")
    G.remove(1)
    print(f"After removing 1's: {str(G)}")
    G.expand([10])
    print(f'Expanding Array with a list with one element: {str(G)}')
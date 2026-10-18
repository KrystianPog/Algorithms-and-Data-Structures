# lista 4 zadanie 1

import time
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

class Empty(Exception):
    pass

class LinkedStack:
    #--- -Node class- ---
    class _Node:
        __slots__ = '_element', '_next' #faster memory access

        def __init__(self,element,next):
            self._element = element
            self._next = next

    #--- -Stack methods- ---
    def __init__(self): #empty stack
        self._head = None
        self._size = 0

    def __len__(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    def push(self,e):
        self._head = self._Node(e,self._head)
        self._size += 1

    def top(self):
        if self.is_empty():
            raise Empty('Stack is empty!')
        return self._head._element

    def pop(self):
        if self.is_empty():
            raise Empty('Stack is empty!')
        answer = self._head._element
        self._head = self._head._next
        self._size -= 1
        return answer

def timer() -> tuple:
    """Return size of the arguments and their respective times while calculating time of a given function"""
    times = [[] for _ in range(5)]
    nr_of_args = [[] for _ in range(5)]
    stack = LinkedStack()

    for number in range(0,10**4,100):
        start_1 = time.process_time()
        for _ in range(10**5):
            stack.push(number)
        end_1 = time.process_time() - start_1

        start_2 = time.process_time()
        for _ in range(10**6):
            len(stack)
        end_2  = time.process_time() - start_2

        start_3 = time.process_time()
        for _ in range(10**6):
            stack.is_empty()
        end_3 = time.process_time() - start_3

        start_4 = time.process_time()
        for _ in range(10**6):
            stack.top()
        end_4 = time.process_time() - start_4

        start_5 = time.process_time()
        for _ in range(10**5):
            stack.pop()
        end_5 = time.process_time() - start_5

        for index in range(5):
            exec(f'times[{index}].append(end_{index+1})')

        for index in range(5):
            nr_of_args[index].append(number)

    return nr_of_args, times

def visualise(nr_of_args: list, times: list, names: list) -> None:
    """Shows a plot of times of given methods in LinkedStack"""
    def curve1(x,a,b):
        return a*x + b

    x2 = (np.arange(10**4))
    fig, axs = plt.subplots(2, 3, figsize=(9,6))
    fig.suptitle('LinkedStack methods', fontsize='large')

    for index in range(len(times)):
        popt, pcov = curve_fit(curve1, nr_of_args[index], times[index])

        ax = axs[(index+1)%2, index%3]
        ax.plot(nr_of_args[index], times[index], 'ro', label='Dane')
        ax.plot(x2, curve1(x2, *popt), label='Hipoteza')
        ax.set_title(names[index])
        ax.set_xlabel('Size of Stack')
        ax.set_ylabel('Time')
        ax.legend(loc = 'upper right')

    axs[0,2].remove()
    fig.tight_layout()
    plt.show()

if __name__ == '__main__':
    x,y = timer()
    visualise(x, y, ['push', 'len', 'is_empty', 'top', 'pop'])
# lista 1 zadanie 2

import time
import matplotlib.pyplot as plt
import random
import numpy as np
from scipy.optimize import curve_fit

def example1(S):
    """Return the sum of the elements in sequence S."""
    n = len(S)
    total = 0
    for j in range(n):
        total += S[j]
    return total

def example2(S):
    """Return the sum of the elements with even index in sequence S."""
    n = len(S)
    total = 0
    for j in range(0, n, 2):
        total += S[j]
    return total

def example3(S):
    """Return the sum of the prex sums of sequence S."""
    n = len(S)
    total = 0
    for j in range(n):
        for k in range(1+j):
            total += S[k]
    return total

def example4(A, B): # assume that A and B have equal length
    """Return the number of elements in B equal to the sum of prexsums in A."""
    n = len(A)
    count = 0
    for i in range(n):
        total = 0
        for j in range(n):
            for k in range(1+j):
                total += A[k]
        if B[i] == total:
            count += 1
    return count

def timer1(func,repetitions,args):
    """Return size of the arguments and their respective times while calculating time of a given function"""
    x = []
    y = []

    for i in args:
        n = len(i)
        start = time.process_time()
        for _ in range(10**repetitions):
            func(i)
        end = time.process_time() - start

        x.append(n)
        y.append(end)
    
    return x, y

def timer2(func,repetitions,*args):
    """Return size of the arguments and their respective times while calculating time of a given function"""
    x = []
    y = []

    for i in args[0]:
        j = args[1][args[0].index(i)]
        n = len(i)
        start = time.process_time()
        for _ in range(10**repetitions):
            func(i,j)
        end = time.process_time() - start

        x.append(n)
        y.append(end)
    
    return x, y


#Example 1 fited to the ax+b
x, y = timer1(example1, 3, [[random.randrange(0,100) for _ in range(random.randrange(10**4))]for _ in range(10)])
def curve1(x,a,b):
    return a*x + b
popt, pcov = curve_fit(curve1, x, y)

x2 = (np.arange(10**4))
plt.plot(x, y, 'ro', label='Dane')
plt.plot(x2, curve1(x2, *popt), label='Hipoteza')
plt.title("example1")
plt.legend()
plt.show()

#Example 2 fited to the ax+b
x, y = timer1(example2, 3, [[random.randrange(0,100) for _ in range(random.randrange(10**4))]for _ in range(10)])
def curve1(x,a,b):
    return a*x + b
popt, pcov = curve_fit(curve1, x, y)

x2 = (np.arange(10**4))
plt.plot(x, y, 'ro', label='Dane')
plt.plot(x2, curve1(x2, *popt), label='Hipoteza')
plt.title("example2")
plt.legend()
plt.show()

#Example 3 fited to the ax^2+b
x, y = timer1(example3, 0, [[random.randrange(0,100) for _ in range(random.randrange(10**4))]for _ in range(10)])
def curve1(x,a,b): 
    return a*x**2 + b
popt, pcov = curve_fit(curve1, x, y)

x2 = (np.arange(10**4))
plt.plot(x, y, 'ro', label='Dane')
plt.plot(x2, curve1(x2, *popt), label='Hipoteza')
plt.title("example3")
plt.legend()
plt.show()

#Example 4 fited to the ax^3+b
x, y = timer2(example4, 0, [[random.randrange(0,10) for _ in range(10**x)]for x in range(4)], 
              [[random.randrange(0,10) for _ in range(10**x)]for x in range(4)])
def curve1(x,a,b): 
    return a*x**3 + b
popt, pcov = curve_fit(curve1, x, y)

x2 = (np.arange(10**3))
plt.plot(x, y, 'ro', label='Dane')
plt.plot(x2, curve1(x2, *popt), label='Hipoteza')
plt.title("example4")
plt.legend()
plt.show()
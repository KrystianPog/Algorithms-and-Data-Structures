# lista 1 zadanie 3

import time
import matplotlib.pyplot as plt
import random
import numpy  as np
from scipy.optimize import curve_fit

def timer(args):
    """Return size of the arguments and their respective times while calculating time of a given function"""
    x = []
    y = []

    for i in args:
        n = len(i)
        start = time.process_time()
        for _ in range(100):
            sorted(i)
        end = time.process_time() - start

        x.append(n)
        y.append(end)
    
    return x, y


#Sorted function fited to the a*x*log(x)+b
x,y = timer([[random.randrange(0,100) for _ in range(random.randrange(10**5))]for _ in range(10)])
def curve1(x,a,b): 
    return a*x*np.log(x) + b
popt, pcov = curve_fit(curve1, x, y)

x2 = (np.arange(10**5))
plt.plot(x, y, 'ro', label='Dane')
plt.plot(x2, curve1(x2, *popt), label='Hipoteza')
plt.title("sorted")
plt.legend()
plt.show()
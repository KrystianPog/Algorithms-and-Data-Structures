# lista 3 zadanie 2

import time
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

def pop_timer(max_pop: int) -> None:
    """Shows a plot of time that it takes to pop on a given index"""
    zeros = [0 for _ in range(2*max_pop + 1)]
    numbers_list = [i for i in range (max_pop + 1)]
    times_list = []
    for i in range(max_pop + 1):

        total_time = 0
        for _ in range(max_pop):

            start = time.process_time()
            for _ in range (max_pop):
                zeros.pop(i)
            end = time.process_time() - start
            total_time += end

            zeros = [0 for _ in range(2*max_pop + 1)]

        times_list.append(total_time)

    plt.plot(numbers_list, times_list, 'ro', label='Dane')

    x2 = (np.arange(max_pop))
    def curve1(x,a,b): 
        return a*x + b
    popt, pcov = curve_fit(curve1, numbers_list, times_list)
    plt.plot(x2, curve1(x2, *popt), label='Hipoteza')

    plt.xlabel('pop index')
    plt.ylabel('time')
    plt.title('Pop method time comparison on given index')
    plt.legend()
    plt.show()

if __name__ == '__main__':
    pop_timer(1000)
# lista 3 zadanie 4

import time
import matplotlib.pyplot as plt

def append_or_extend() -> None:
    """Shows the comparisson betwen append and extend methods"""
    start_list = []
    numbers_list = []
    times_1 = []
    times_2 = []
    for i in range(5,9):
        numbers_list.append(f'10^{i}')
        zeros = [0 for _ in range(10**i)]
        
        start_1 = time.process_time()
        start_list.extend(zeros)
        end_1 = time.process_time() - start_1
        times_1.append(end_1)
        
        start_list = []

        start_2 = time.process_time()
        for _ in range(10**i):
            start_list.append(0)
        end_2 = time.process_time() - start_2
        times_2.append(end_2)

    plt.subplot(1,2,1)
    plt.title('extend', color = 'blue')
    plt.xlabel('number of elements')
    plt.ylabel('time')
    plt.bar(numbers_list, times_1, color = 'blue')

    plt.subplot(1,2,2)
    plt.title('append', color = 'red')
    plt.xlabel('number of elements')
    plt.bar(numbers_list, times_2, color= 'red')
    plt.show()

if __name__ == '__main__':
    append_or_extend()
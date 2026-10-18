# lista 5 zadanie 7

import random
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

def slowsort(arr: list, low = None, high = None):
    """133309 iterations for arr of size 50"""
    yield arr
    if low is None:
        low = 0
    if high is None:
        high = len(arr) - 1

    if low >= high:
        return
    middle = (low + high)//2
    for step in slowsort(arr, low, middle):
        yield step
    for step in slowsort(arr, middle+1, high):
        yield step

    if arr[high] < arr[middle]:
        arr[high], arr[middle] = arr[middle], arr[high]
    for step in slowsort(arr, low, high-1):
        yield step

def show_slowsort(arr: list, generator, save, save_frames = 100_000_000):
    n = len(arr)
    fig, ax = plt.subplots()
    ax.set_title('Slowsort')
 
    bar_chart = ax.bar(range(n), arr, align="edge")
    ax.set_xlim(0, n)
    ax.set_ylim(0, max(arr)*1.1)

    text = ax.text(0.01, 0.95, "", transform = ax.transAxes)
    iteration = [0]
    def animate(array, rects, iteration):
        for rect, val in zip(rects, array):
            rect.set_height(val)
        iteration[0] += 1
        text.set_text(f"iterations: {iteration[0]}")

    anim = FuncAnimation(fig, func=animate, fargs=(bar_chart, iteration),
                         frames=generator, interval=1,
                         repeat=False, save_count=save_frames)

    plt.show()
    if save:
        writer = PillowWriter(fps=30)
        anim.save('Slowsort' + ".gif", writer=writer)

# Testy

def test_slowsort():
    for size in range(100):
        arr = [random.randint(0,100) for _ in range(size)]
        soorted_arr = sorted(arr)
        arr = list(slowsort(arr))[-1]
        if arr != soorted_arr:
            assert False

if __name__ == '__main__':
    arr = [i for i in range(1,10)]
    random.shuffle(arr)
    show_slowsort(arr, slowsort(arr), False)
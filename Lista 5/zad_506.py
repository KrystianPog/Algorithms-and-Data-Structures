# lista 5 zadanie 6

import random

def partition(arr: list, low: int, high: int):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i+1], arr[high] = arr[high], arr[i+1]
    return i+1

def quicksort_in_place(arr: list, low=None, high=None):
    """quicksort algorithm that works in place"""
    if low is None:
        low = 0
    if high is None:
        high = len(arr) - 1

    if low < high:
        pivot_index = partition(arr, low, high)
        quicksort_in_place(arr, low, pivot_index - 1)
        quicksort_in_place(arr, pivot_index + 1, high)

def quicksort_non_recursive(arr: list):
    """quicksort algorithm that in non recursive"""
    stack = [(0, len(arr)-1)]
    while stack:
        low, high = stack.pop()
        if low < high:
            pivot_index = partition(arr, low, high)
            stack.append((low, pivot_index-1))
            stack.append((pivot_index+1, high))

# Testy

def test_quicksort_in_place():
    for size in range(100):
        arr = [random.randint(0,100) for _ in range(size)]
        sorted_arr = sorted(arr)
        quicksort_in_place(arr)
        if arr != sorted_arr:
            assert False

def test_quicksort_non_recursive():
    for size in range(100):
        arr = [random.randint(0,100) for _ in range(size)]
        soorted_arr = sorted(arr)
        quicksort_non_recursive(arr)
        if arr != soorted_arr:
            assert False
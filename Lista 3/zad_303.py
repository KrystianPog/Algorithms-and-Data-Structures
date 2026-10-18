# lista 3 zadanie 3

import random

def sum_of_elements(matrix: list[list]) -> int:
    """Returns a sum of elements in a matrix"""
    if not isinstance(matrix, list):
        raise TypeError('matrix should be a list of lists')

    total = 0
    n = len(matrix)
    for row in matrix:
        if not isinstance(row, list):
            raise TypeError('matrix should be a list of lists')

        if len(row) != n:
            raise TypeError('matrix should be of n x n form')

        for value in row:
            total += value
    
    return total

if __name__ == '__main__':
    for i in range(1000):
        a = 0
        total = 0
        lst = [[random.randint(-100,100) for _ in range(5)] for _ in range(5)]
        for row in lst:
            total += sum(row)
        if total != sum_of_elements(lst):
            a += 1
    if a == 0:
        print('Function sum_of_elements works!')
# lista 2 zadanie 3
import random

def find_max_min(sequence: list, n: int) -> tuple:
    """Return the max and min value in a sequence in a tuple form"""
    if n==1:
        return (sequence[0], sequence[0])

    else:
        if sequence[n-1] > find_max_min(sequence,n-1)[0]:
            max_value = sequence[n-1]
        else:
            max_value = find_max_min(sequence,n-1)[0]

        if sequence[n-1] < find_max_min(sequence,n-1)[1]:
            min_value = sequence[n-1]
        else:
            min_value = find_max_min(sequence,n-1)[1]

        return (max_value, min_value)

def test_find_min_max():
    test_list = [random.randint(0,100) for _ in range(10)]
    n = len(test_list)
    for _ in range(100):
        if max(test_list) != find_max_min(test_list, n)[0] or min(test_list) != find_max_min(test_list, n)[1]:
            assert False
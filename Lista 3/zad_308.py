# lista 3 zadanie 8

from lista_3 import Stack

def permutations(n: int) -> list:
    """Returns all permutations of all natural numbers up to n including n"""
    numbers = [i+1 for i in range(n)]
    permutation = []
    stack = Stack()
    stack.push(-1)
    perms = []

    while len(stack):
        index = stack.pop()
        index += 1
        while index < len(numbers):
            if numbers[index] not in permutation:
                break
            index += 1
        else:
            if(len(permutation)):
                permutation.pop()
            continue
        stack.push(index)
        stack.push(-1)
        permutation.append(numbers[index])
        if len(permutation) == len(numbers):
            perms.append(list(permutation))
    return perms
 
if __name__ == '__main__':
    for i in range(4):
        print(f'Permutacje liczb naturalnych do {i+1}: {permutations(i+1)}')
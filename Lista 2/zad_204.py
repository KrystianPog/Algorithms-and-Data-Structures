# lista 3 zadanie 4

def multiply(m: int, n: int) -> int:
    """Returns m times n"""
    if n != 0:
        return m + multiply(m,n-1)
    else:
        return 0

if __name__ == "__main__":
    print(multiply(0,6))
    print(multiply(6,0))
    print(multiply(0,0))
    print(multiply(7,6))
    print(multiply(6,7))
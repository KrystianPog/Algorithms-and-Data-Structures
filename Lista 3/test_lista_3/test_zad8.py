import pytest
from zad_308 import permutations as permutations


def get_perms(n):
    try:
        return permutations(n)
    except:
        return permutations(list(range(1, n + 1)))


def unique(lt: list):
    for i, el in enumerate(lt):
        if el in lt[i + 1 :]:
            continue
        yield el


def factorial(n):
    assert n >= 0
    return 1 if n == 0 else n * factorial(n - 1)


@pytest.mark.parametrize("n", (2, 3,4,5))
def test_permutations(n):
    perms: list = get_perms(n)
    expected_n = factorial(n)
    assert len(perms) == expected_n
    assert len(list(unique(perms))) == expected_n
    for p in perms:
        for i in range(1, n+1):
            assert i in p

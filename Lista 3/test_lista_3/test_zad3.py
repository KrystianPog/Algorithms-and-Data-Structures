import pytest

from zad_303 import sum_of_elements as matrix_sum


@pytest.mark.parametrize(
    "matrix",
    (
        [[1, 2, 3, 4], [2, 3, 4, 5], [3, 4, 5, 6], [8, 4, 3, 1]],
        [[1, 2], [2, 5]],
    ),
)
def test_sum(matrix):
    actual = sum([sum(line) for line in matrix])
    expected = matrix_sum(matrix)
    assert actual == expected


@pytest.mark.parametrize(
    "matrix",
    (
        [[1, 2, 3, 4], [2, 3, 4, 5, 2], [3, 4, 5, 6], [8, 4, 3, 1]],
        [[1, 2], [2, 5], [3, 3]],
    ),
)
def test_sum_error(matrix):
    actual = sum([sum(line) for line in matrix])
    try:
        with pytest.raises(Exception):
            expected = matrix_sum(matrix)
    except:
        expected = matrix_sum(matrix)
        assert expected != actual
        assert type(expected) is str

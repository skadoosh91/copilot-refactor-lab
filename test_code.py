import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([], []),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 1, 2], [1, 2, 3]),
        ([5, -1, 5, 0], [-1, 0, 5, 5]),
    ],
)
def test_bubble_sort(values, expected):
    result = bubble_sort(values)

    assert result == expected
    assert result is values


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([], 0),
        ([1, 2, 3], 14),
        ([0, 0, 0], 0),
        ([-2, 3], 13),
        ((number for number in [1, 2, 3]), 14),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected

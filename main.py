# a basic bubble sort
def bubble_sort(arr):
    """Sort a list in place using the bubble sort algorithm.

    Args:
        arr: The list of comparable values to sort.

    Returns:
        The sorted list.
    """
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def sum_of_squares(numbers):
    """Return the sum of the squares of all values in an iterable."""
    return sum(x ** 2 for x in numbers)

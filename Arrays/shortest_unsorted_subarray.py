"""Find the shortest contiguous range that must be sorted.

A single left-to-right maximum scan finds the right boundary; a
right-to-left minimum scan finds the left boundary. Time O(n), space O(1).
"""


def shortest_unsorted_range(values: list[int]) -> tuple[int, int] | None:
    """Return inclusive (left, right), or None when values are already sorted."""
    n = len(values)
    right = -1
    running_max = values[0] if values else 0
    for index in range(1, n):
        if values[index] < running_max:
            right = index
        else:
            running_max = values[index]

    if right == -1:
        return None

    left = n
    running_min = values[-1]
    for index in range(n - 2, -1, -1):
        if values[index] > running_min:
            left = index
        else:
            running_min = values[index]
    return left, right


if __name__ == "__main__":
    assert shortest_unsorted_range([2, 6, 4, 8, 10, 9, 15]) == (1, 5)
    assert shortest_unsorted_range([1, 2, 3, 4]) is None
    assert shortest_unsorted_range([1, 3, 2, 2, 2]) == (1, 4)
    assert shortest_unsorted_range([2, 1]) == (0, 1)
    assert shortest_unsorted_range([]) is None
    print("All shortest-unsorted-range examples passed.")

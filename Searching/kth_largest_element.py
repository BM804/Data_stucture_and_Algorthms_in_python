"""Select the kth largest value using a size-k min-heap.

Time: O(n log k); extra space: O(k). Duplicates count as separate values.
"""

import heapq
from collections.abc import Sequence


def kth_largest(values: Sequence[int], k: int) -> int:
    """Return the kth largest item; raise ValueError when k is out of range."""
    if not 1 <= k <= len(values):
        raise ValueError("k must be between 1 and the number of values")

    smallest_of_largest: list[int] = []
    for value in values:
        if len(smallest_of_largest) < k:
            heapq.heappush(smallest_of_largest, value)
        elif value > smallest_of_largest[0]:
            heapq.heapreplace(smallest_of_largest, value)
    return smallest_of_largest[0]


if __name__ == "__main__":
    assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    assert kth_largest([-8, -2, -5], 1) == -2
    for values, k in [([], 1), ([1], 0), ([1], 2)]:
        try:
            kth_largest(values, k)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid k must raise ValueError")
    print("All kth-largest examples passed.")

"""Find the length of the longest consecutive integer run in an unsorted list.

Starts runs only at values without a predecessor. Expected O(n) time and
O(n) auxiliary space using a hash set.
"""


def longest_consecutive(values: list[int]) -> int:
    numbers = set(values)
    longest = 0

    for value in numbers:
        if value - 1 not in numbers:
            end = value + 1
            while end in numbers:
                end += 1
            longest = max(longest, end - value)

    return longest


if __name__ == "__main__":
    assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    assert longest_consecutive([]) == 0
    assert longest_consecutive([5, 5, 5]) == 1
    print("All longest-consecutive examples passed.")

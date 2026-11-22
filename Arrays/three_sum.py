"""Return unique value triplets that sum to zero.

Sorts a copy, then uses a two-pointer scan for each first value.
Time: O(n^2); extra space: O(n) for the sorted copy and results.
"""


def three_sum(values: list[int]) -> list[list[int]]:
    ordered = sorted(values)
    triplets: list[list[int]] = []

    for first in range(len(ordered) - 2):
        if first > 0 and ordered[first] == ordered[first - 1]:
            continue
        if ordered[first] > 0:
            break

        left, right = first + 1, len(ordered) - 1
        while left < right:
            total = ordered[first] + ordered[left] + ordered[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                triplets.append([ordered[first], ordered[left], ordered[right]])
                left += 1
                right -= 1
                while left < right and ordered[left] == ordered[left - 1]:
                    left += 1
                while left < right and ordered[right] == ordered[right + 1]:
                    right -= 1

    return triplets


if __name__ == "__main__":
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum([0, 0, 0, 0]) == [[0, 0, 0]]
    assert three_sum([1, 2, -2, -1]) == []
    original = [3, -1, -2, 0]
    three_sum(original)
    assert original == [3, -1, -2, 0]
    print("All three-sum examples passed.")

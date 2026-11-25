"""Select the largest set of mutually non-overlapping intervals.

Intervals are half-open: [start, end), so an interval may start exactly
when the previous one ends. Time: O(n log n); extra space: O(n).
"""

from collections.abc import Iterable


def maximum_non_overlapping(intervals: Iterable[tuple[int, int]]) -> list[tuple[int, int]]:
    """Return a maximum-size compatible subset, ordered by end time."""
    ordered = sorted(intervals, key=lambda interval: (interval[1], interval[0]))
    chosen: list[tuple[int, int]] = []
    last_end: int | None = None

    for start, end in ordered:
        if start > end:
            raise ValueError("interval start must not exceed its end")
        if last_end is None or start >= last_end:
            chosen.append((start, end))
            last_end = end

    return chosen


if __name__ == "__main__":
    assert maximum_non_overlapping([(1, 3), (2, 4), (3, 5), (6, 8)]) == [(1, 3), (3, 5), (6, 8)]
    assert maximum_non_overlapping([]) == []
    assert maximum_non_overlapping([(2, 2), (2, 3)]) == [(2, 2), (2, 3)]
    try:
        maximum_non_overlapping([(4, 2)])
    except ValueError:
        pass
    else:
        raise AssertionError("reversed intervals must raise ValueError")
    print("All interval scheduling examples passed.")

"""For each day, find how many days until a warmer temperature.

Uses a decreasing monotonic stack of unresolved day indices.
Time: O(n); extra space: O(n).
"""


def days_until_warmer(temperatures: list[int]) -> list[int]:
    waits = [0] * len(temperatures)
    unresolved: list[int] = []

    for day, temperature in enumerate(temperatures):
        while unresolved and temperatures[unresolved[-1]] < temperature:
            previous_day = unresolved.pop()
            waits[previous_day] = day - previous_day
        unresolved.append(day)

    return waits


if __name__ == "__main__":
    assert days_until_warmer([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert days_until_warmer([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert days_until_warmer([60, 50, 40]) == [0, 0, 0]
    assert days_until_warmer([]) == []
    print("All daily temperatures examples passed.")

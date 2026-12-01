"""Determine whether jumps can reach the final array index.

Each value is the maximum forward jump from that position. Greedily
track the farthest reachable index. Time O(n); extra space O(1).
"""


def can_reach_end(max_jumps: list[int]) -> bool:
    if not max_jumps:
        return False
    if any(distance < 0 for distance in max_jumps):
        raise ValueError("jump lengths must be non-negative")

    farthest = 0
    for index, distance in enumerate(max_jumps):
        if index > farthest:
            return False
        farthest = max(farthest, index + distance)
        if farthest >= len(max_jumps) - 1:
            return True
    return True


if __name__ == "__main__":
    assert can_reach_end([2, 3, 1, 1, 4])
    assert not can_reach_end([3, 2, 1, 0, 4])
    assert can_reach_end([0])
    assert not can_reach_end([])
    try:
        can_reach_end([1, -1])
    except ValueError:
        pass
    else:
        raise AssertionError("negative jumps must raise ValueError")
    print("All jump-game examples passed.")

"""Find the longest contiguous well-formed parentheses substring.

Two directional scans handle unmatched opening and closing brackets.
Time: O(n); extra space: O(1).
"""


def longest_valid_parentheses(text: str) -> int:
    longest = left = right = 0

    for char in text:
        if char == "(":
            left += 1
        elif char == ")":
            right += 1
        else:
            raise ValueError("input may contain only '(' and ')'")

        if left == right:
            longest = max(longest, 2 * right)
        elif right > left:
            left = right = 0

    left = right = 0
    for char in reversed(text):
        if char == "(":
            left += 1
        else:
            right += 1

        if left == right:
            longest = max(longest, 2 * left)
        elif left > right:
            left = right = 0

    return longest


if __name__ == "__main__":
    assert longest_valid_parentheses("(()") == 2
    assert longest_valid_parentheses(")()())") == 4
    assert longest_valid_parentheses("") == 0
    assert longest_valid_parentheses("()(()") == 2
    try:
        longest_valid_parentheses("()x")
    except ValueError:
        pass
    else:
        raise AssertionError("invalid characters must raise ValueError")
    print("All longest-valid-parentheses examples passed.")

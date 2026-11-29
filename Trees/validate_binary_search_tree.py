"""Validate strict binary search tree ordering in O(n) time and O(h) space.

Bounds are propagated through the tree, which catches violations deeper
than a node's immediate parent.
"""


class Node:
    def __init__(self, value: int, left: "Node | None" = None, right: "Node | None" = None):
        self.value = value
        self.left = left
        self.right = right


def is_valid_bst(root: Node | None) -> bool:
    def validate(node: Node | None, lower: int | None, upper: int | None) -> bool:
        if node is None:
            return True
        if lower is not None and node.value <= lower:
            return False
        if upper is not None and node.value >= upper:
            return False
        return validate(node.left, lower, node.value) and validate(node.right, node.value, upper)

    return validate(root, None, None)


if __name__ == "__main__":
    assert is_valid_bst(Node(5, Node(3, Node(2), Node(4)), Node(7, Node(6), Node(8))))
    assert not is_valid_bst(Node(5, Node(1), Node(4, Node(3), Node(6))))
    assert not is_valid_bst(Node(2, Node(2), None))  # duplicates are invalid
    assert is_valid_bst(None)
    print("All BST validation examples passed.")

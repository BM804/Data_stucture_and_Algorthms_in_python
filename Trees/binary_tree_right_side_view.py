"""Return the nodes visible when a binary tree is viewed from the right.

Level-order traversal visits each node once. Time: O(n); space: O(w),
where w is the maximum tree width.
"""

from collections import deque


class Node:
    def __init__(self, value: int, left: "Node | None" = None, right: "Node | None" = None):
        self.value = value
        self.left = left
        self.right = right


def right_side_view(root: Node | None) -> list[int]:
    if root is None:
        return []

    visible: list[int] = []
    queue = deque([root])
    while queue:
        level_size = len(queue)
        for index in range(level_size):
            node = queue.popleft()
            if index == level_size - 1:
                visible.append(node.value)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
    return visible


if __name__ == "__main__":
    root = Node(1, Node(2, None, Node(5)), Node(3, None, Node(4)))
    assert right_side_view(root) == [1, 3, 4]
    assert right_side_view(Node(1, Node(2))) == [1, 2]
    assert right_side_view(None) == []
    print("All right-side-view examples passed.")

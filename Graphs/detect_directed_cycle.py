"""Detect a directed cycle with depth-first search and three-color marking.

Adjacency maps each vertex to its outgoing neighbors. Vertices appearing
only as neighbors are included automatically. Time and space: O(V + E).
"""


def has_directed_cycle(graph: dict[int, list[int]]) -> bool:
    vertices = set(graph)
    for neighbors in graph.values():
        vertices.update(neighbors)

    # 0 = unseen, 1 = active on the DFS path, 2 = fully processed.
    state = {vertex: 0 for vertex in vertices}

    def visit(vertex: int) -> bool:
        state[vertex] = 1
        for neighbor in graph.get(vertex, []):
            if state[neighbor] == 1:
                return True
            if state[neighbor] == 0 and visit(neighbor):
                return True
        state[vertex] = 2
        return False

    return any(state[vertex] == 0 and visit(vertex) for vertex in vertices)


if __name__ == "__main__":
    assert has_directed_cycle({1: [2], 2: [3], 3: [1]})
    assert not has_directed_cycle({1: [2, 3], 2: [4], 3: [4], 4: []})
    assert has_directed_cycle({7: [7]})
    assert not has_directed_cycle({})
    print("All directed-cycle examples passed.")

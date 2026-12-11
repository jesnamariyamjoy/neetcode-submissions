"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        def build(row: int, col: int, size: int) -> 'Node':
            first = grid[row][col]
            is_uniform = True

            for r in range(row, row + size):
                for c in range(col, col + size):
                    if grid[r][c] != first:
                        is_uniform = False
                        break
                if not is_uniform:
                    break

            if is_uniform:
                return Node(val=bool(first), isLeaf=True)

            half = size // 2
            return Node(
                val=True,
                isLeaf=False,
                topLeft=build(row, col, half),
                topRight=build(row, col + half, half),
                bottomLeft=build(row + half, col, half),
                bottomRight=build(row + half, col + half, half),
            )

        return build(0, 0, len(grid))
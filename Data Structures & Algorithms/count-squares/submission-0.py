from collections import defaultdict


class CountSquares:

    def __init__(self):
        self.pts_count = defaultdict(int)
        self.pts = []

    def add(self, point: List[int]) -> None:
        pt = (point[0], point[1])
        self.pts_count[pt] += 1
        self.pts.append(pt)

    def count(self, point: List[int]) -> int:
        qx, qy = point[0], point[1]
        total = 0

        for x, y in self.pts:
            if abs(x - qx) != abs(y - qy) or x == qx or y == qy:
                continue
            total += self.pts_count[(x, qy)] * self.pts_count[(qx, y)]

        return total
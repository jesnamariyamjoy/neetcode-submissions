from typing import List


class Solution:
    def minOperations(self, boxes: str) -> List[int]:
        n = len(boxes)
        ans = [0] * n

        # Left-to-right: cost from balls at indices < i
        ops = 0
        balls = 0
        for i in range(n):
            ans[i] += ops
            if boxes[i] == "1":
                balls += 1
            ops += balls

        # Right-to-left: cost from balls at indices > i
        ops = 0
        balls = 0
        for i in range(n - 1, -1, -1):
            ans[i] += ops
            if boxes[i] == "1":
                balls += 1
            ops += balls

        return ans
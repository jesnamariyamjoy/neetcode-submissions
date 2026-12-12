import heapq
from typing import List


class Solution:
    def findMaximizedCapital(
        self, k: int, w: int, profits: List[int], capital: List[int]
    ) -> int:
        n = len(profits)
        projects = sorted(zip(capital, profits))

        max_heap = []  # stores -profit for affordable projects
        ptr = 0

        for _ in range(k):
            # Unlock all projects whose capital requirement is met by current capital `w`
            while ptr < n and projects[ptr][0] <= w:
                heapq.heappush(max_heap, -projects[ptr][1])
                ptr += 1

            # No affordable projects remaining
            if not max_heap:
                break

            w += -heapq.heappop(max_heap)

        return w
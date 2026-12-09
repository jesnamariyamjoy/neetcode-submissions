from collections import defaultdict, deque
from typing import List


class Solution:
    def checkIfPrerequisite(
        self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]
    ) -> List[bool]:
        adj = defaultdict(list)
        for a, b in prerequisites:
            adj[a].append(b)

        # prereq[u][v] is True if course u is a prerequisite of course v
        prereq = [[False] * numCourses for _ in range(numCourses)]

        for start in range(numCourses):
            queue = deque([start])
            visited = {start}
            while queue:
                curr = queue.popleft()
                for nxt in adj[curr]:
                    if nxt not in visited:
                        visited.add(nxt)
                        prereq[start][nxt] = True
                        queue.append(nxt)

        return [prereq[u][v] for u, v in queries]
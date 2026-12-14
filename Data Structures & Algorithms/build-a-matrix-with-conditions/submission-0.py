from collections import deque


class Solution:
    def buildMatrix(
        self, k: int, rowConditions: list[list[int]], colConditions: list[list[int]]
    ) -> list[list[int]]:
        def topo_sort(conditions: list[list[int]]) -> list[int]:
            adj: list[list[int]] = [[] for _ in range(k + 1)]
            in_degree = [0] * (k + 1)
            seen = set()

            for u, v in conditions:
                if (u, v) not in seen:
                    seen.add((u, v))
                    adj[u].append(v)
                    in_degree[v] += 1

            q = deque([node for node in range(1, k + 1) if in_degree[node] == 0])
            order: list[int] = []

            while q:
                curr = q.popleft()
                order.append(curr)
                for nxt in adj[curr]:
                    in_degree[nxt] -= 1
                    if in_degree[nxt] == 0:
                        q.append(nxt)

            return order if len(order) == k else []

        row_order = topo_sort(rowConditions)
        if not row_order:
            return []

        col_order = topo_sort(colConditions)
        if not col_order:
            return []

        row_idx = {val: idx for idx, val in enumerate(row_order)}
        col_idx = {val: idx for idx, val in enumerate(col_order)}

        grid = [[0] * k for _ in range(k)]
        for val in range(1, k + 1):
            grid[row_idx[val]][col_idx[val]] = val

        return grid
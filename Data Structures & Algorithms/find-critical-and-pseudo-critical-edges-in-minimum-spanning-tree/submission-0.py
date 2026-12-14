class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        self.components -= 1
        return True


class Solution:
    def findCriticalAndPseudoCriticalEdges(
        self, n: int, edges: list[list[int]]
    ) -> list[list[int]]:
        indexed_edges = sorted(
            ((w, u, v, i) for i, (u, v, w) in enumerate(edges)),
            key=lambda x: x[0],
        )

        def build_mst(skip_idx: int = -1, force_edge: tuple[int, int, int] | None = None) -> int:
            dsu = DSU(n)
            cost = 0

            if force_edge is not None:
                w, u, v = force_edge
                if dsu.union(u, v):
                    cost += w

            for w, u, v, idx in indexed_edges:
                if idx == skip_idx:
                    continue
                if dsu.union(u, v):
                    cost += w

            return cost if dsu.components == 1 else float("inf")

        base_weight = build_mst()
        critical: list[int] = []
        pseudo_critical: list[int] = []

        for w, u, v, idx in indexed_edges:
            if build_mst(skip_idx=idx) > base_weight:
                critical.append(idx)
            elif build_mst(force_edge=(w, u, v)) == base_weight:
                pseudo_critical.append(idx)

        return [critical, pseudo_critical]
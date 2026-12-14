class DSU:
    def __init__(self, size: int):
        self.parent = list(range(size))
        self.rank = [0] * size

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1


class Solution:
    def canTraverseAllPairs(self, nums: list[int]) -> bool:
        n = len(nums)
        if n == 1:
            return True

        max_val = max(nums)
        if max_val == 1 or any(x == 1 for x in nums):
            return False

        # Smallest prime factor (SPF) sieve up to max_val
        spf = list(range(max_val + 1))
        for i in range(2, int(max_val**0.5) + 1):
            if spf[i] == i:
                for multiple in range(i * i, max_val + 1, i):
                    if spf[multiple] == multiple:
                        spf[multiple] = i

        # Indices 0..n-1 represent array elements; n + p represents prime factor p
        dsu = DSU(n + max_val + 1)

        for idx, val in enumerate(nums):
            x = val
            while x > 1:
                p = spf[x]
                dsu.union(idx, n + p)
                while x % p == 0:
                    x //= p

        root0 = dsu.find(0)
        return all(dsu.find(i) == root0 for i in range(1, n))
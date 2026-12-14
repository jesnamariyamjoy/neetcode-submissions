class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        balance = [0] * (n + 1)

        for truster, trustee in trust:
            balance[truster] -= 1
            balance[trustee] += 1

        target = n - 1
        for person in range(1, n + 1):
            if balance[person] == target:
                return person

        return -1
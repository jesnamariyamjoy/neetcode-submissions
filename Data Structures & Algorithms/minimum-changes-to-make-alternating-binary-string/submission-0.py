class Solution:
    def minOperations(self, s: str) -> int:
        cost_start_0 = 0
        for i, ch in enumerate(s):
            expected = '0' if i % 2 == 0 else '1'
            if ch != expected:
                cost_start_0 += 1

        return min(cost_start_0, len(s) - cost_start_0)
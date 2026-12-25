class Solution:
    def numOfSubarrays(self, arr: List[int]) -> int:
        MOD = 10**9 + 7
        even_count = 1  # prefix sum 0 (empty prefix) is even
        odd_count = 0
        parity = 0
        ans = 0

        for x in arr:
            parity ^= x & 1
            if parity == 1:
                ans = (ans + even_count) % MOD
                odd_count += 1
            else:
                ans = (ans + odd_count) % MOD
                even_count += 1

        return ans
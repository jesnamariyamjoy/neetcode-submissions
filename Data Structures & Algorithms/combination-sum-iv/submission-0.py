class Solution:
    def combinationSum4(self, nums: list[int], target: int) -> int:
        nums.sort()
        dp = [0] * (target + 1)
        dp[0] = 1

        for s in range(1, target + 1):
            for num in nums:
                if num > s:
                    break
                dp[s] += dp[s - num]

        return dp[target]
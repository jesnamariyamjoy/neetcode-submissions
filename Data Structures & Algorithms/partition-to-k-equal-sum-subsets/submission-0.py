class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        total = sum(nums)
        if total % k != 0:
            return False

        target = total // k
        nums.sort(reverse=True)
        n = len(nums)

        if nums[0] > target:
            return False

        memo: dict[int, bool] = {}

        def backtrack(start: int, mask: int, curr_sum: int, completed: int) -> bool:
            if completed == k:
                return True

            if curr_sum == target:
                res = backtrack(0, mask, 0, completed + 1)
                memo[mask] = res
                return res

            if mask in memo:
                return memo[mask]

            for i in range(start, n):
                if (mask >> i) & 1:
                    continue
                if curr_sum + nums[i] > target:
                    continue

                if backtrack(i + 1, mask | (1 << i), curr_sum + nums[i], completed):
                    return True

            memo[mask] = False
            return False

        return backtrack(0, 0, 0, 0)
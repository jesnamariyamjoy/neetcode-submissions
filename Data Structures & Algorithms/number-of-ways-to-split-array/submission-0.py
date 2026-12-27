class Solution:
    def waysToSplitArray(self, nums: list[int]) -> int:
        total = sum(nums)
        left_sum = 0
        valid_splits = 0

        # Only n - 1 splits exist; stop before the last element so suffix is non-empty.
        for i in range(len(nums) - 1):
            left_sum += nums[i]
            right_sum = total - left_sum
            if left_sum >= right_sum:
                valid_splits += 1

        return valid_splits
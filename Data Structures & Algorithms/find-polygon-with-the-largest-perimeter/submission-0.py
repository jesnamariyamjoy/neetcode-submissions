from typing import List


class Solution:
    def largestPerimeter(self, nums: List[int]) -> int:
        nums.sort()
        prefix_sum = 0
        ans = -1

        for i, side in enumerate(nums):
            if i >= 2 and prefix_sum > side:
                ans = prefix_sum + side
            prefix_sum += side

        return ans
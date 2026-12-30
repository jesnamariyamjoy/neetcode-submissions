from typing import List


class Solution:
    def getSumAbsoluteDifferences(self, nums: List[int]) -> List[int]:
        n = len(nums)
        total_sum = sum(nums)
        left_sum = 0
        result = []

        for i, x in enumerate(nums):
            right_sum = total_sum - left_sum - x
            left_cost = i * x - left_sum
            right_cost = right_sum - (n - 1 - i) * x
            result.append(left_cost + right_cost)
            left_sum += x

        return result
from typing import List


class Solution:

    def splitArray(self, nums: List[int], k: int) -> int:
        low = max(nums)
        high = sum(nums)

        def can_split(max_subarray_sum: int) -> bool:
            subarrays = 1
            current_sum = 0
            for x in nums:
                if current_sum + x > max_subarray_sum:
                    subarrays += 1
                    current_sum = x
                    if subarrays > k:
                        return False
                else:
                    current_sum += x
            return True

        while low < high:
            mid = low + (high - low) // 2
            if can_split(mid):
                high = mid
            else:
                low = mid + 1

        return low
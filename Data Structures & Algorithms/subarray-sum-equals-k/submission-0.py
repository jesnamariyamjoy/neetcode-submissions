from collections import defaultdict
from typing import List


class Solution:

    def subarraySum(self, nums: List[int], k: int) -> int:
        count_map = defaultdict(int)
        count_map[0] = 1  # Empty prefix sum before index 0

        curr_sum = 0
        ans = 0

        for num in nums:
            curr_sum += num
            ans += count_map[curr_sum - k]
            count_map[curr_sum] += 1

        return ans
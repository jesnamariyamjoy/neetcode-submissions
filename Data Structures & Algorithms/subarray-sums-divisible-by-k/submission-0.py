from collections import defaultdict
from typing import List


class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        remainder_counts = defaultdict(int)
        remainder_counts[0] = 1

        prefix_sum = 0
        count = 0

        for num in nums:
            prefix_sum += num
            rem = prefix_sum % k
            count += remainder_counts[rem]
            remainder_counts[rem] += 1

        return count
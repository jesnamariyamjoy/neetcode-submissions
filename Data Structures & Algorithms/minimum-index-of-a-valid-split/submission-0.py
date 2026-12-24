from collections import Counter
from typing import List


class Solution:
    def minimumIndex(self, nums: List[int]) -> int:
        n = len(nums)
        counts = Counter(nums)
        dom, total_count = max(counts.items(), key=lambda item: item[1])

        left_count = 0
        for i in range(n - 1):
            if nums[i] == dom:
                left_count += 1
            right_count = total_count - left_count

            if left_count * 2 > i + 1 and right_count * 2 > n - i - 1:
                return i

        return -1
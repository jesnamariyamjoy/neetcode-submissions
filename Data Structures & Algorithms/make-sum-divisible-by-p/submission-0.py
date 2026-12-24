from typing import List


class Solution:
    def minSubarray(self, nums: List[int], p: int) -> int:
        total = sum(nums)
        target = total % p
        if target == 0:
            return 0

        n = len(nums)
        last_index = {0: -1}
        prefix = 0
        min_len = n

        for i, num in enumerate(nums):
            prefix = (prefix + num) % p
            need = (prefix - target) % p
            if need in last_index:
                min_len = min(min_len, i - last_index[need])
            last_index[prefix] = i

        return -1 if min_len >= n else min_len
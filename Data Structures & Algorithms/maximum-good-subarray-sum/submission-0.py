from typing import List

class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        # Maps a value x -> smallest prefix sum of nums[0..i-1] where nums[i] == x
        min_prefix = {}
        prefix_sum = 0
        best = None

        for x in nums:
            # Record candidate start at index j (prefix before x is prefix_sum)
            if x not in min_prefix or prefix_sum < min_prefix[x]:
                min_prefix[x] = prefix_sum

            prefix_sum += x

            # Check both targets: x - k and x + k
            for target in (x - k, x + k):
                if target in min_prefix:
                    candidate = prefix_sum - min_prefix[target]
                    if best is None or candidate > best:
                        best = candidate

        return best if best is not None else 0
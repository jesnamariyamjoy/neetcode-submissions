class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        remainder_to_idx = {0: -1}
        prefix_sum = 0

        for i, x in enumerate(nums):
            prefix_sum += x
            r = prefix_sum % k

            if r in remainder_to_idx:
                if i - remainder_to_idx[r] >= 2:
                    return True
            else:
                remainder_to_idx[r] = i

        return False
class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        dup = -1
        for num in nums:
            idx = abs(num) - 1
            if nums[idx] < 0:
                dup = abs(num)
            else:
                nums[idx] = -nums[idx]

        missing = -1
        for i, num in enumerate(nums):
            if num > 0:
                missing = i + 1
                break

        return [dup, missing]
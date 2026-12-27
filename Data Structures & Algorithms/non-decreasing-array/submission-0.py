class Solution:
    def checkPossibility(self, nums: list[int]) -> bool:
        violations = 0

        for i in range(len(nums) - 1):
            if nums[i] > nums[i + 1]:
                violations += 1
                if violations > 1:
                    return False

                # Can we fix by lowering nums[i] (i == 0 or nums[i - 1] <= nums[i + 1])
                # OR by raising nums[i + 1] (i + 2 >= len(nums) or nums[i] <= nums[i + 2])?
                can_lower_left = (i == 0) or (nums[i - 1] <= nums[i + 1])
                can_raise_right = (i + 2 >= len(nums)) or (nums[i] <= nums[i + 2])

                if not (can_lower_left or can_raise_right):
                    return False

        return True
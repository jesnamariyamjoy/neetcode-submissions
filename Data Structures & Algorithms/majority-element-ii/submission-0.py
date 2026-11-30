class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        cand1 = cand2 = 0
        count1 = count2 = 0

        for num in nums:
            if num == cand1:
                count1 += 1
            elif num == cand2:
                count2 += 1
            elif count1 == 0:
                cand1, count1 = num, 1
            elif count2 == 0:
                cand2, count2 = num, 1
            else:
                count1 -= 1
                count2 -= 1

        threshold = len(nums) // 3
        result: list[int] = []
        for cand in ({cand1, cand2} if count1 > 0 and count2 > 0 else (cand1,)):
            if nums.count(cand) > threshold:
                result.append(cand)

        return result
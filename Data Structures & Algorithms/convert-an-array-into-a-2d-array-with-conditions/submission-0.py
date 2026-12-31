class Solution:
    def findMatrix(self, nums: List[int]) -> List[List[int]]:
        freq = [0] * (len(nums) + 1)
        result: List[List[int]] = []

        for num in nums:
            row_idx = freq[num]
            if row_idx == len(result):
                result.append([])
            result[row_idx].append(num)
            freq[num] += 1

        return result
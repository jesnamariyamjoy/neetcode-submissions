class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        freq = {}
        pairs = 0
        for num in nums:
            count = freq.get(num, 0)
            pairs += count
            freq[num] = count + 1
        return pairs
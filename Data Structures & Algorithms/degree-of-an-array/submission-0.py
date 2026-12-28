class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        count = {}
        first = {}
        last = {}

        for i, x in enumerate(nums):
            count[x] = count.get(x, 0) + 1
            if x not in first:
                first[x] = i
            last[x] = i

        degree = max(count.values())
        ans = len(nums)

        for x, freq in count.items():
            if freq == degree:
                length = last[x] - first[x] + 1
                if length < ans:
                    ans = length

        return ans
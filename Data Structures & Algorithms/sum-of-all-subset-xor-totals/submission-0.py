from functools import reduce
from operator import or_
from typing import List


class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        or_all = reduce(or_, nums, 0)
        return or_all << (len(nums) - 1)
# """
# This is MountainArray's API interface.
# You should not implement it, or speculate about its implementation
# """
# class MountainArray:
#     def get(self, index: int) -> int:
#     def length(self) -> int:


class Solution:

    def findInMountainArray(self, target: int, mountainArr: "MountainArray") -> int:
        n = mountainArr.length()
        cache = {}

        def get_val(idx: int) -> int:
            if idx not in cache:
                cache[idx] = mountainArr.get(idx)
            return cache[idx]

        # 1. Find the peak index
        left, right = 0, n - 1
        while left < right:
            mid = left + (right - left) // 2
            if get_val(mid) < get_val(mid + 1):
                left = mid + 1
            else:
                right = mid
        peak = left

        # 2. Binary search strictly ascending left part [0..peak]
        lo, hi = 0, peak
        while lo <= hi:
            mid = lo + (hi - lo) // 2
            val = get_val(mid)
            if val == target:
                return mid
            elif val < target:
                lo = mid + 1
            else:
                hi = mid - 1

        # 3. Binary search strictly descending right part [peak + 1..n - 1]
        lo, hi = peak + 1, n - 1
        while lo <= hi:
            mid = lo + (hi - lo) // 2
            val = get_val(mid)
            if val == target:
                return mid
            elif val > target:
                lo = mid + 1
            else:
                hi = mid - 1

        return -1
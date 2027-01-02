from typing import List

class Solution:
    def longestCommonPrefix(self, arr1: List[int], arr2: List[int]) -> int:
        prefixes = set()

        # Collect all decimal prefixes from arr1
        for num in arr1:
            while num > 0:
                prefixes.add(num)
                num //= 10

        best = 0

        # Check each number in arr2 against arr1's prefixes
        for num in arr2:
            while num > 0:
                if num in prefixes:
                    # Number of decimal digits in `num`
                    best = max(best, len(str(num)))
                    break
                num //= 10

        return best
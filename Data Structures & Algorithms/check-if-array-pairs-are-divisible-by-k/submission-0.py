from typing import List

class Solution:
    def canArrange(self, arr: List[int], k: int) -> bool:
        counts = [0] * k

        for num in arr:
            counts[num % k] += 1

        # Elements divisible by k must pair with each other
        if counts[0] % 2 != 0:
            return False

        # Check complementary remainders r and k - r
        for r in range(1, k // 2 + 1):
            if r == k - r:
                # Middle remainder (only when k is even) must be even
                if counts[r] % 2 != 0:
                    return False
            elif counts[r] != counts[k - r]:
                return False

        return True
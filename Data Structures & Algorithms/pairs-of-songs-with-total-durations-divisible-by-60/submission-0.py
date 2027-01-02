from typing import List

class Solution:
    def numPairsDivisibleBy60(self, time: List[int]) -> int:
        counts = [0] * 60
        pairs = 0

        for t in time:
            r = t % 60
            complement = (60 - r) % 60
            pairs += counts[complement]
            counts[r] += 1

        return pairs
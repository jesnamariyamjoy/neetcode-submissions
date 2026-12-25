from collections import defaultdict
from math import gcd

class Solution:
    def interchangeableRectangles(self, rectangles: List[List[int]]) -> int:
        count = defaultdict(int)
        ans = 0

        for w, h in rectangles:
            g = gcd(w, h)
            key = (w // g, h // g)
            ans += count[key]
            count[key] += 1

        return ans
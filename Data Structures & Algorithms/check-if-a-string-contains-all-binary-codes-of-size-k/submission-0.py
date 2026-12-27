class Solution:
    def hasAllCodes(self, s: str, k: int) -> bool:
        needed = 1 << k
        if len(s) - k + 1 < needed:
            return False

        seen = set()
        mask = (1 << k) - 1
        val = 0

        for i, ch in enumerate(s):
            val = ((val << 1) & mask) | (ch == "1")
            if i >= k - 1:
                seen.add(val)
                if len(seen) == needed:
                    return True

        return False
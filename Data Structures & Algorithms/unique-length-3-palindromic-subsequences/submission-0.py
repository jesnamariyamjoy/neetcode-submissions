class Solution:
    def countPalindromicSubsequence(self, s: str) -> int:
        total = 0

        for ch in set(s):
            first = s.find(ch)
            last = s.rfind(ch)
            if first + 1 < last:
                total += len(set(s[first + 1 : last]))

        return total
class Solution:
    def firstUniqChar(self, s: str) -> int:
        count = [0] * 26
        base = ord("a")

        for ch in s:
            count[ord(ch) - base] += 1

        for i, ch in enumerate(s):
            if count[ord(ch) - base] == 1:
                return i

        return -1
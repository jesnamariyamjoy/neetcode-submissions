class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        first_pos = {}
        best = -1

        for i, ch in enumerate(s):
            if ch in first_pos:
                best = max(best, i - first_pos[ch] - 1)
            else:
                first_pos[ch] = i

        return best
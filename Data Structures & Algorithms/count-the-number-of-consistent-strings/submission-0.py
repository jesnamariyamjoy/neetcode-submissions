class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        mask = 0
        for ch in allowed:
            mask |= 1 << (ord(ch) - ord('a'))

        consistent = 0
        for word in words:
            word_mask = 0
            for ch in word:
                word_mask |= 1 << (ord(ch) - ord('a'))
            if (word_mask & ~mask) == 0:
                consistent += 1

        return consistent
from collections import Counter

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(ransomNote) > len(magazine):
            return False

        counts = Counter(magazine)
        for ch in ransomNote:
            if counts[ch] == 0:
                return False
            counts[ch] -= 1

        return True
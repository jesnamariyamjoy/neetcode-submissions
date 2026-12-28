class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        diff = [0] * 26

        for c1, c2 in zip(word1, word2):
            diff[ord(c1) - ord("a")] += 1
            diff[ord(c2) - ord("a")] -= 1

        return all(abs(d) <= 3 for d in diff)
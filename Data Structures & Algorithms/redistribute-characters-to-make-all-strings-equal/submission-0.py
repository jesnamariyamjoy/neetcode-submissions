from collections import Counter

class Solution:
    def makeEqual(self, words: List[str]) -> bool:
        n = len(words)
        freq = Counter()

        for word in words:
            freq.update(word)

        return all(count % n == 0 for count in freq.values())
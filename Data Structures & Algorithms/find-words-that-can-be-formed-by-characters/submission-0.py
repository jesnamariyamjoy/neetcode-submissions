from collections import Counter

class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        base = Counter(chars)
        total = 0

        for word in words:
            word_count = Counter(word)
            if all(count <= base[ch] for ch, count in word_count.items()):
                total += len(word)

        return total
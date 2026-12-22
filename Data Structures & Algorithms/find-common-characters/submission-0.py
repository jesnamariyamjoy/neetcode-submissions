class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        base = ord("a")

        def count_word(word: str) -> List[int]:
            freq = [0] * 26
            for ch in word:
                freq[ord(ch) - base] += 1
            return freq

        min_freq = count_word(words[0])
        for word in words[1:]:
            curr_freq = count_word(word)
            for i in range(26):
                if curr_freq[i] < min_freq[i]:
                    min_freq[i] = curr_freq[i]

        result = []
        for i in range(26):
            if min_freq[i] > 0:
                result.extend([chr(base + i)] * min_freq[i])

        return result
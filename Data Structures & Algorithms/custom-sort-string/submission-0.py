from collections import Counter


class Solution:
    def customSortString(self, order: str, s: str) -> str:
        counts = Counter(s)
        result = []

        for ch in order:
            if counts[ch]:
                result.append(ch * counts[ch])
                counts[ch] = 0

        for ch, freq in counts.items():
            if freq:
                result.append(ch * freq)

        return "".join(result)
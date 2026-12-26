class Solution:
    def findRepeatedDnaSequences(self, s: str) -> list[str]:
        n = len(s)
        if n <= 10:
            return []

        codes = {'A': 0, 'C': 1, 'G': 2, 'T': 3}
        mask = (1 << 20) - 1  # Keep only the lowest 20 bits (10 chars * 2 bits)

        rolling = 0
        seen = set()
        repeated = set()

        for i in range(n):
            rolling = ((rolling << 2) & mask) | codes[s[i]]
            if i >= 9:
                if rolling in seen:
                    repeated.add(s[i - 9 : i + 1])
                else:
                    seen.add(rolling)

        return list(repeated)
from typing import List

class Solution:
    def wordSubsets(self, words1: List[str], words2: List[str]) -> List[str]:
        base = ord('a')
        max_req = [0] * 26

        for b in words2:
            freq = [0] * 26
            for ch in b:
                freq[ord(ch) - base] += 1
            for i in range(26):
                if freq[i] > max_req[i]:
                    max_req[i] = freq[i]

        result = []
        for w in words1:
            freq = [0] * 26
            for ch in w:
                freq[ord(ch) - base] += 1
            if all(freq[i] >= max_req[i] for i in range(26)):
                result.append(w)

        return result
class Solution:
    def isAlienSorted(self, words: list[str], order: str) -> bool:
        rank = {ch: idx for idx, ch in enumerate(order)}

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            min_len = min(len(w1), len(w2))

            for k in range(min_len):
                if w1[k] != w2[k]:
                    if rank[w1[k]] > rank[w2[k]]:
                        return False
                    break
            else:
                if len(w1) > len(w2):
                    return False

        return True
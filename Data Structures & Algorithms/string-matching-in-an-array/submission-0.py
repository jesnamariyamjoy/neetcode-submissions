class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        ans = []
        for i, w in enumerate(words):
            for j, other in enumerate(words):
                if i != j and w in other:
                    ans.append(w)
                    break
        return ans
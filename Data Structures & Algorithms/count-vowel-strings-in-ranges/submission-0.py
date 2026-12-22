class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        vowels = {"a", "e", "i", "o", "u"}
        prefix = [0] * (len(words) + 1)

        for i, w in enumerate(words):
            is_valid = 1 if (w[0] in vowels and w[-1] in vowels) else 0
            prefix[i + 1] = prefix[i] + is_valid

        ans = []
        for l, r in queries:
            ans.append(prefix[r + 1] - prefix[l])

        return ans
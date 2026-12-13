class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        word_set = set(wordDict)
        if not word_set:
            return []

        max_len = max(len(w) for w in word_set)
        n = len(s)
        memo: dict[int, list[str]] = {}

        def dfs(start: int) -> list[str]:
            if start in memo:
                return memo[start]

            if start == n:
                return [""]

            sentences: list[str] = []
            limit = min(n, start + max_len)

            for end in range(start + 1, limit + 1):
                word = s[start:end]
                if word in word_set:
                    for suffix in dfs(end):
                        if suffix:
                            sentences.append(f"{word} {suffix}")
                        else:
                            sentences.append(word)

            memo[start] = sentences
            return sentences

        return dfs(0)
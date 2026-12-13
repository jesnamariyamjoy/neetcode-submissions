class Solution:
    def minExtraChar(self, s: str, dictionary: list[str]) -> int:
        words = set(dictionary)
        n = len(s)
        max_len = max((len(w) for w in words), default=0)

        # dp[i] = minimum extra characters in s[i:]
        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            dp[i] = 1 + dp[i + 1]
            limit = min(n, i + max_len)
            for end in range(i + 1, limit + 1):
                if s[i:end] in words and dp[end] < dp[i]:
                    dp[i] = dp[end]

        return dp[0]
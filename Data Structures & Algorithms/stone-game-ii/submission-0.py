from typing import List


class Solution:

  def stoneGameII(self, piles: List[int]) -> int:
    n = len(piles)

    # suffix[i] = sum(piles[i:])
    suffix = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
      suffix[i] = suffix[i + 1] + piles[i]

    # dp[i][m]: max stones current player gets from index i with M = m
    dp = [[0] * (n + 1) for _ in range(n)]

    for i in range(n - 1, -1, -1):
      for m in range(1, n + 1):
        # Can take all remaining piles
        if i + 2 * m >= n:
          dp[i][m] = suffix[i]
        else:
          min_opponent = float("inf")
          for x in range(1, 2 * m + 1):
            min_opponent = min(min_opponent, dp[i + x][max(m, x)])
          dp[i][m] = suffix[i] - min_opponent

    return dp[0][1]
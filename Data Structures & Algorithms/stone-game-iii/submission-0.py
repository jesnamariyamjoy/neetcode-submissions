from typing import List


class Solution:

  def stoneGameIII(self, stoneValue: List[int]) -> str:
    n = len(stoneValue)
    # dp1 = dp[i + 1], dp2 = dp[i + 2], dp3 = dp[i + 3]
    dp1 = dp2 = dp3 = 0

    for i in range(n - 1, -1, -1):
      best = float("-inf")
      take = 0

      # Take 1, 2, or 3 stones
      if i + 1 <= n:
        take += stoneValue[i]
        best = max(best, take - dp1)
      if i + 2 <= n:
        take += stoneValue[i + 1]
        best = max(best, take - dp2)
      if i + 3 <= n:
        take += stoneValue[i + 2]
        best = max(best, take - dp3)

      dp3, dp2, dp1 = dp2, dp1, best

    if dp1 > 0:
      return "Alice"
    if dp1 < 0:
      return "Bob"
    return "Tie"
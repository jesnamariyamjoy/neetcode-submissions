class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        n = len(s)
        if s[-1] == '1':
            return False
        
        dp = [False] * n
        dp[0] = True
        window_reachable = 0  # Count of reachable indices in [i - maxJump, i - minJump]
        
        for i in range(1, n):
            # Add index entering the valid jump-from window
            if i >= minJump and dp[i - minJump]:
                window_reachable += 1
                
            # Remove index leaving the valid jump-from window
            if i > maxJump and dp[i - maxJump - 1]:
                window_reachable -= 1
                
            # Reachable if current cell is '0' and at least one source index is reachable
            if s[i] == '0' and window_reachable > 0:
                dp[i] = True
                
        return dp[-1]
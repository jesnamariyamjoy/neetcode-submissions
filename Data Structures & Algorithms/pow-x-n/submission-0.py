class Solution:
    def myPow(self, x: float, n: int) -> float:
        exp = n
        if exp < 0:
            x = 1.0 / x
            exp = -exp

        ans = 1.0
        base = x

        while exp > 0:
            if exp & 1:
                ans *= base
            base *= base
            exp >>= 1

        return ans
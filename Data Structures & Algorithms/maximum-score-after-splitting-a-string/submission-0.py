class Solution:
    def maxScore(self, s: str) -> int:
        ones = s.count('1')
        zeros = 0
        best = 0

        for ch in s[:-1]:
            if ch == '0':
                zeros += 1
            else:
                ones -= 1
            if zeros + ones > best:
                best = zeros + ones

        return best
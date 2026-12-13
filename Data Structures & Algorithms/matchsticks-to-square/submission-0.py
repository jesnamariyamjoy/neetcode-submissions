class Solution:
    def makesquare(self, matchsticks: list[int]) -> bool:
        total = sum(matchsticks)
        if len(matchsticks) < 4 or total % 4 != 0:
            return False

        target = total // 4
        matchsticks.sort(reverse=True)
        if matchsticks[0] > target:
            return False

        sides = [0] * 4
        n = len(matchsticks)

        def backtrack(idx: int) -> bool:
            if idx == n:
                return sides[0] == sides[1] == sides[2] == sides[3] == target

            stick = matchsticks[idx]
            tried_lengths: set[int] = set()

            for s in range(4):
                curr_len = sides[s]
                if curr_len in tried_lengths or curr_len + stick > target:
                    continue

                tried_lengths.add(curr_len)
                sides[s] += stick

                if backtrack(idx + 1):
                    return True

                sides[s] -= stick

            return False

        return backtrack(0)
class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        count = [0] * 101
        for h in heights:
            count[h] += 1

        mismatches = 0
        curr_height = 1

        for h in heights:
            while count[curr_height] == 0:
                curr_height += 1
            if h != curr_height:
                mismatches += 1
            count[curr_height] -= 1

        return mismatches
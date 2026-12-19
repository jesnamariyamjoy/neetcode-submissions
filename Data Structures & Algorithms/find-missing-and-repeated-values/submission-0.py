from typing import List


class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        n = len(grid)
        total = n * n

        expected_sum = total * (total + 1) // 2
        expected_sq_sum = total * (total + 1) * (2 * total + 1) // 6

        actual_sum = 0
        actual_sq_sum = 0
        for row in grid:
            for val in row:
                actual_sum += val
                actual_sq_sum += val * val

        diff = actual_sum - expected_sum          # a - b
        sq_diff = actual_sq_sum - expected_sq_sum  # a^2 - b^2

        sum_ab = sq_diff // diff                   # a + b
        repeated = (sum_ab + diff) // 2            # a
        missing = repeated - diff                  # b

        return [repeated, missing]
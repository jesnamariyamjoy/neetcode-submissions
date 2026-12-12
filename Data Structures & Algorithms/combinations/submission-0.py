from typing import List


class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        result: List[List[int]] = []
        path: List[int] = []

        def backtrack(start: int) -> None:
            if len(path) == k:
                result.append(path[:])
                return

            needed = k - len(path)
            upper_bound = n - needed + 1

            for num in range(start, upper_bound + 1):
                path.append(num)
                backtrack(num + 1)
                path.pop()

        backtrack(1)
        return result
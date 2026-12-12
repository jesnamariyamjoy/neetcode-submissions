from typing import List


class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        max_loc = max(to for _, _, to in trips)
        diff = [0] * (max_loc + 1)

        for passengers, start, end in trips:
            diff[start] += passengers
            diff[end] -= passengers

        current_passengers = 0
        for delta in diff:
            current_passengers += delta
            if current_passengers > capacity:
                return False

        return True
from typing import List


class Solution:

    def shipWithinDays(self, weights: List[int], days: int) -> int:
        low = max(weights)
        high = sum(weights)

        def can_ship(capacity: int) -> bool:
            days_needed = 1
            current_load = 0
            for w in weights:
                if current_load + w > capacity:
                    days_needed += 1
                    current_load = w
                    if days_needed > days:
                        return False
                else:
                    current_load += w
            return True

        while low < high:
            mid = low + (high - low) // 2
            if can_ship(mid):
                high = mid
            else:
                low = mid + 1

        return low
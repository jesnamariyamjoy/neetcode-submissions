from typing import List


class Solution:
    def sortJumbled(self, mapping: List[int], nums: List[int]) -> List[int]:
        def get_mapped_value(num: int) -> int:
            if num == 0:
                return mapping[0]

            mapped = 0
            place = 1
            while num > 0:
                digit = num % 10
                mapped += mapping[digit] * place
                place *= 10
                num //= 10
            return mapped

        decorated = [
            (get_mapped_value(num), idx, num)
            for idx, num in enumerate(nums)
        ]
        decorated.sort(key=lambda item: (item[0], item[1]))
        return [num for _, _, num in decorated]
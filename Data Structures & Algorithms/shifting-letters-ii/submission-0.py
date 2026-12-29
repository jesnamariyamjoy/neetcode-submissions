from typing import List

class Solution:
    def shiftingLetters(self, s: str, shifts: List[List[int]]) -> str:
        n = len(s)
        diff = [0] * (n + 1)

        for start, end, direction in shifts:
            delta = 1 if direction == 1 else -1
            diff[start] += delta
            diff[end + 1] -= delta

        result = []
        current_shift = 0
        base = ord('a')

        for i, ch in enumerate(s):
            current_shift += diff[i]
            new_pos = (ord(ch) - base + current_shift) % 26
            result.append(chr(base + new_pos))

        return "".join(result)
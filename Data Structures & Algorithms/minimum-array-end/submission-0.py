class Solution:
    def minEnd(self, n: int, x: int) -> int:
        ans = x
        m = n - 1
        bit_pos = 0

        while m > 0:
            # Find the next zero-bit position in x
            while (x >> bit_pos) & 1:
                bit_pos += 1

            # Place the lowest bit of m into that zero-bit slot
            if m & 1:
                ans |= 1 << bit_pos

            m >>= 1
            bit_pos += 1

        return ans
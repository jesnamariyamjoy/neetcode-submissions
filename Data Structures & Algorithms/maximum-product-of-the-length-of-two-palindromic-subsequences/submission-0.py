class Solution:
    def maxProduct(self, s: str) -> int:
        n = len(s)
        pal = {}

        for mask in range(1, 1 << n):
            chars = [s[i] for i in range(n) if (mask >> i) & 1]
            if chars == chars[::-1]:
                pal[mask] = len(chars)

        ans = 0
        masks = list(pal.keys())
        m = len(masks)

        for i in range(m):
            m1 = masks[i]
            len1 = pal[m1]
            for j in range(i + 1, m):
                m2 = masks[j]
                if (m1 & m2) == 0:
                    prod = len1 * pal[m2]
                    if prod > ans:
                        ans = prod

        return ans
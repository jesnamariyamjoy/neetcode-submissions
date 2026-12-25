class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        n, k = len(s), len(p)
        if n < k:
            return []

        p_count = [0] * 26
        s_count = [0] * 26
        base = ord('a')

        for ch in p:
            p_count[ord(ch) - base] += 1

        for i in range(k):
            s_count[ord(s[i]) - base] += 1

        matches = sum(1 for c in range(26) if p_count[c] == s_count[c])
        res = [0] if matches == 26 else []

        for i in range(k, n):
            # Add incoming character s[i]
            add_idx = ord(s[i]) - base
            if s_count[add_idx] == p_count[add_idx]:
                matches -= 1
            s_count[add_idx] += 1
            if s_count[add_idx] == p_count[add_idx]:
                matches += 1

            # Remove outgoing character s[i - k]
            rem_idx = ord(s[i - k]) - base
            if s_count[rem_idx] == p_count[rem_idx]:
                matches -= 1
            s_count[rem_idx] -= 1
            if s_count[rem_idx] == p_count[rem_idx]:
                matches += 1

            if matches == 26:
                res.append(i - k + 1)

        return res
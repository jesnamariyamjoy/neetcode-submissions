class Solution:
    def partitionString(self, s: str) -> int:
        partitions = 1
        seen = set()

        for ch in s:
            if ch in seen:
                partitions += 1
                seen = {ch}
            else:
                seen.add(ch)

        return partitions
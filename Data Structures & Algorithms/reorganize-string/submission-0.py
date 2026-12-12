import heapq
from collections import Counter


class Solution:
    def reorganizeString(self, s: str) -> str:
        counts = Counter(s)
        max_freq = max(counts.values())

        # Impossible if any character appears more than ceil(len(s) / 2) times
        if max_freq > (len(s) + 1) // 2:
            return ""

        max_heap = [(-cnt, ch) for ch, cnt in counts.items()]
        heapq.heapify(max_heap)

        result = []
        prev = None  # holds (-remaining_count, char) from the previous step

        while max_heap:
            neg_cnt, ch = heapq.heappop(max_heap)
            result.append(ch)

            # Re-enable the previously held character now that `ch` has been placed
            if prev:
                heapq.heappush(max_heap, prev)
                prev = None

            # Hold `ch` back for one step if it still has remaining occurrences
            if neg_cnt + 1 < 0:
                prev = (neg_cnt + 1, ch)

        return "".join(result) if len(result) == len(s) else ""
import heapq


class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        max_heap = []
        for cnt, ch in ((a, "a"), (b, "b"), (c, "c")):
            if cnt > 0:
                heapq.heappush(max_heap, (-cnt, ch))

        result = []

        while max_heap:
            neg_cnt1, ch1 = heapq.heappop(max_heap)

            # Avoid forming three identical characters in a row
            if len(result) >= 2 and result[-1] == ch1 and result[-2] == ch1:
                if not max_heap:
                    break

                neg_cnt2, ch2 = heapq.heappop(max_heap)
                result.append(ch2)

                if neg_cnt2 + 1 < 0:
                    heapq.heappush(max_heap, (neg_cnt2 + 1, ch2))

                # Put the blocked highest-count character back for the next turn
                heapq.heappush(max_heap, (neg_cnt1, ch1))
            else:
                result.append(ch1)
                if neg_cnt1 + 1 < 0:
                    heapq.heappush(max_heap, (neg_cnt1 + 1, ch1))

        return "".join(result)
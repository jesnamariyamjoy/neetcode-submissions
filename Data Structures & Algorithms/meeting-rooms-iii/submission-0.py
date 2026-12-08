import heapq


class Solution:
    def mostBooked(self, n: int, meetings: list[list[int]]) -> int:
        meetings.sort(key=lambda m: m[0])

        available = list(range(n))
        heapq.heapify(available)

        busy: list[tuple[int, int]] = []  # (end_time, room)
        count = [0] * n

        for start, end in meetings:
            while busy and busy[0][0] <= start:
                _, room = heapq.heappop(busy)
                heapq.heappush(available, room)

            if available:
                room = heapq.heappop(available)
                heapq.heappush(busy, (end, room))
            else:
                earliest_end, room = heapq.heappop(busy)
                duration = end - start
                heapq.heappush(busy, (earliest_end + duration, room))

            count[room] += 1

        best_room = 0
        for r in range(1, n):
            if count[r] > count[best_room]:
                best_room = r

        return best_room
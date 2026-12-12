import heapq
from typing import List


class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        n = len(tasks)
        # (enqueueTime, processingTime, originalIndex)
        indexed_tasks = sorted(
            (enqueue, proc, idx) for idx, (enqueue, proc) in enumerate(tasks)
        )

        min_heap = []  # stores (processingTime, originalIndex)
        result = []
        time = 0
        ptr = 0

        while ptr < n or min_heap:
            # If no task is currently available, fast-forward time to the next arrival
            if not min_heap and time < indexed_tasks[ptr][0]:
                time = indexed_tasks[ptr][0]

            # Push all tasks that have arrived by `time`
            while ptr < n and indexed_tasks[ptr][0] <= time:
                _, proc_time, orig_idx = indexed_tasks[ptr]
                heapq.heappush(min_heap, (proc_time, orig_idx))
                ptr += 1

            # Run the shortest available task (tie-breaker: smallest original index)
            proc_time, orig_idx = heapq.heappop(min_heap)
            time += proc_time
            result.append(orig_idx)

        return result
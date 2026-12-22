class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        target = tickets[k]
        total = 0

        for i, count in enumerate(tickets):
            if i <= k:
                total += min(count, target)
            else:
                total += min(count, target - 1)

        return total
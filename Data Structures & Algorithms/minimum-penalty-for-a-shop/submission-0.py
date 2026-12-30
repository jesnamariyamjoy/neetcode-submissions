class Solution:
    def bestClosingTime(self, customers: str) -> int:
        curr_penalty = 0
        min_penalty = 0
        best_hour = 0

        for i, ch in enumerate(customers):
            if ch == 'Y':
                curr_penalty -= 1
            else:
                curr_penalty += 1

            if curr_penalty < min_penalty:
                min_penalty = curr_penalty
                best_hour = i + 1

        return best_hour
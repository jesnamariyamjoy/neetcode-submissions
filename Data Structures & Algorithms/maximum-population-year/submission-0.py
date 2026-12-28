class Solution:
    def maximumPopulation(self, logs: List[List[int]]) -> int:
        diff = [0] * 101

        for birth, death in logs:
            diff[birth - 1950] += 1
            diff[death - 1950] -= 1

        max_pop = 0
        max_year = 1950
        curr_pop = 0

        for i in range(101):
            curr_pop += diff[i]
            if curr_pop > max_pop:
                max_pop = curr_pop
                max_year = 1950 + i

        return max_year
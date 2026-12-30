class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:
        tower = [[float(poured)]]

        for r in range(query_row):
            next_row = [0.0] * (r + 2)
            for c in range(r + 1):
                overflow = max(0.0, tower[r][c] - 1.0)
                if overflow > 0.0:
                    half = overflow / 2.0
                    next_row[c] += half
                    next_row[c + 1] += half
            tower.append(next_row)

        return min(1.0, tower[query_row][query_glass])
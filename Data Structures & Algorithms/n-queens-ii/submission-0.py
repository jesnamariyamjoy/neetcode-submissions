class Solution:
    def totalNQueens(self, n: int) -> int:
        cols: set[int] = set()
        pos_diags: set[int] = set()
        neg_diags: set[int] = set()

        def backtrack(row: int) -> int:
            if row == n:
                return 1

            count = 0
            for col in range(n):
                pos = row + col
                neg = row - col
                if col in cols or pos in pos_diags or neg in neg_diags:
                    continue

                cols.add(col)
                pos_diags.add(pos)
                neg_diags.add(neg)

                count += backtrack(row + 1)

                cols.remove(col)
                pos_diags.remove(pos)
                neg_diags.remove(neg)

            return count

        return backtrack(0)
class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        cols = set()
        positive_diagonal = set() # r - c
        negative_diagonal = set() # r + c

        res = []
        board = [['.'] * n for _ in range(n)]
        def backtrack(row):
            if row == n:
                res.append([''.join(row) for row in board])
                return

            for col in range(n):
                if (
                    col in cols or
                    (row + col) in positive_diagonal or
                    (row - col) in negative_diagonal
                ):
                    continue
                
                cols.add(col)
                positive_diagonal.add(row + col)
                negative_diagonal.add(row - col)
                board[row][col] = 'Q'

                backtrack(row + 1)

                cols.remove(col)
                positive_diagonal.remove(row + col)
                negative_diagonal.remove(row - col)
                board[row][col] = '.'

        backtrack(0)
        return res
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])

        def dfs(row, col, i):
            if i == len(word):
                return True

            row_inbounds = 0 <= row < ROWS
            col_inbounds = 0 <= col < COLS

            if not (row_inbounds and col_inbounds) or word[i] != board[row][col] or board[row][col] == '#':
                return False

            board[row][col] = '#'
            res = False
            for d_row, d_col in [
                (1, 0),
                (-1, 0),
                (0, 1),
                (0, -1)
            ]:
                res = res or dfs(row + d_row, col + d_col, i + 1)

            board[row][col] = word[i]
            return res

        for row in range(ROWS):
            for col in range(COLS):
                if dfs(row, col, 0):
                    return True

        return False
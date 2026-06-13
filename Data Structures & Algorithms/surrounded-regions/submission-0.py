class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])

        def capture(row, col):
            row_inbounds = 0 <= row < ROWS
            col_inbounds = 0 <= col < COLS

            if not row_inbounds or not col_inbounds or board[row][col] != 'O':
                return

            board[row][col] = "T"
            for new_row, new_col in [
                (row + 1, col),
                (row - 1, col),
                (row, col + 1),
                (row, col - 1)
            ]:
                capture(new_row, new_col)

        for row in range(ROWS):
            if board[row][0] == 'O':
                capture(row, 0)
            if board[row][COLS - 1] == 'O':
                capture(row, COLS - 1)

        for col in range(COLS):
            if board[0][col] == 'O':
                capture(0, col)
            if board[ROWS - 1][col] == 'O':
                capture(ROWS - 1, col)

        for row in range(ROWS):
            for col in range(COLS):
                if board[row][col] == 'O':
                    board[row][col] = 'X'
                if board[row][col] == 'T':
                    board[row][col] = 'O'
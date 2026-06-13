from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        q = deque() # (row, col)
        fresh = 0
        time = 0


        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 2:
                    q.append((row, col))
                if grid[row][col] == 1:
                    fresh += 1

        def addCell(row, col):
            nonlocal fresh
            row_inbounds = 0 <= row < ROWS
            col_inbounds = 0 <= col < COLS
            if row_inbounds and col_inbounds and grid[row][col] == 1:
                grid[row][col] = 2
                q.append((row, col))
                fresh -= 1

        while q and fresh > 0:
            length = len(q)
            for _ in range(length):
                row, col = q.popleft()
                for new_row, new_col in [
                    (row + 1, col),
                    (row - 1, col),
                    (row, col + 1),
                    (row, col - 1)
                ]:
                    addCell(new_row, new_col)
            time += 1

        return time if fresh == 0 else -1
from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])

        visited = set() #(row, col)
        q = deque() #(row, col)

        # Look for trasure chests, append to q for multi source bfs
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 0:
                    visited.add((row, col))
                    q.append((row, col))

        def addCell(row, col):
            row_inbounds = 0 <= row < ROWS
            col_inbounds = 0 <= col < COLS
            if not row_inbounds or not col_inbounds or (row, col) in visited or grid[row][col] == -1:
                return

            visited.add((row, col))
            q.append((row, col))

        distance = 0
        while q:
            for _ in range(len(q)):
                row, col = q.popleft()
                grid[row][col] = distance
                for new_row, new_col in [
                    (row + 1, col),
                    (row - 1, col),
                    (row, col + 1),
                    (row, col - 1),
                ]:
                    addCell(new_row, new_col)
            
            distance += 1


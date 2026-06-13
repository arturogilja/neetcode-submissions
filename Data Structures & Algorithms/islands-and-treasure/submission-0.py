from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        INF = 2147483647

        def bfs(row, col):
            q = deque([(row, col)])
            visited = set()
            steps = 0

            while q:
                for _ in range(len(q)):
                    r, c = q.popleft()
                    if grid[r][c] == 0:
                        return steps

                    for i, j in [
                        (r + 1, c),
                        (r - 1, c),
                        (r, c + 1),
                        (r, c - 1),
                    ]:
                        # Check if inbounds
                        row_inbounds = 0 <= i < ROWS
                        col_inbounds = 0 <= j < COLS

                        if row_inbounds and col_inbounds and (i, j) not in visited and grid[i][j] != -1:
                            visited.add((i, j))
                            q.append((i, j))
                        
                steps += 1
            return INF

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == INF:
                    grid[r][c] = bfs(r, c)
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        pac, atl = set(), set()

        def dfs(row, col, visited, prev_height):
            row_inbounds = 0 <= row < ROWS
            col_inbounds = 0 <= col < COLS
            if ((row, col) in visited or
                not row_inbounds or
                not col_inbounds
            ):
                return

            # Condition is reversed because we're starting bottom to top
            if heights[row][col] < prev_height:
                return

            visited.add((row, col))
            for new_row, new_col in [
                (row + 1, col),
                (row - 1, col),
                (row, col + 1),
                (row, col - 1),
            ]:
                dfs(new_row, new_col, visited, heights[row][col])

        for col in range(COLS):
            dfs(0, col, pac, heights[0][col])
            dfs(ROWS - 1, col, atl, heights[ROWS - 1][col])

        for row in range(ROWS):
            dfs(row, 0, pac, heights[row][0])
            dfs(row, COLS - 1, atl, heights[row][COLS - 1])

        res = []
        for row in range(ROWS):
            for col in range(COLS):
                if (row, col) in pac and (row, col) in atl:
                    res.append([row, col])

        return res
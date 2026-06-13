class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        count = 0
        def dfs(row, col):
            row_inbounds = 0 <= row < len(grid)
            col_inbounds = row_inbounds and 0 <= col < len(grid[row])

            if not row_inbounds or not col_inbounds:
                return False

            if grid[row][col] == '0':
                return False

            if (row, col) in visited:
                return False

            visited.add((row, col))
            for i, j in [
                (row + 1, col),
                (row - 1, col),
                (row, col + 1),
                (row, col - 1)
            ]:
                dfs(i, j)

            return True

        for row, _ in enumerate(grid):
            for col, _ in enumerate(_):
                if dfs(row, col):
                    count += 1


        return count
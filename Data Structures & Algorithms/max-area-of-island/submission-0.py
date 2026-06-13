class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = set() # Set of tuples (row, col)
        max_island = 0
        def dfs(row, col) -> int: # Return size of explored path
            row_inbounds = 0 <= row < len(grid)
            col_inbounds = row_inbounds and 0 <= col < len(grid[row])

            if not row_inbounds or not col_inbounds:
                return 0

            if grid[row][col] == 0:
                return 0

            if (row, col) in visited:
                return 0

            size = 0
            visited.add((row, col))
            for i, j in [
                (row + 1, col),
                (row - 1, col),
                (row, col + 1),
                (row, col - 1)
            ]:
                size += dfs(i, j)

            return 1 + size

        for row, _ in enumerate(grid):
            for col, _ in enumerate(_):
                max_island = max(max_island, dfs(row, col))

        return max_island

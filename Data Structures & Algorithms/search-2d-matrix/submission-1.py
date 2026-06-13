class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Binary search on first element of each row to find the row.
        # matrix[l][0] <= target matrix[r][0]
        # then, when finding the midpoit, it will be the row where the value is
        # Do binary search in that row then

        height = len(matrix)
        width = len(matrix[0])

        t, b = 0, height - 1
        row = None
        while t <= b:
            mid = (t + b) // 2
            if matrix[mid][0] <= target <= matrix[mid][width - 1]:
                l, r = 0, width - 1
                while l <= r:
                    mid_row = (l + r) // 2
                    if matrix[mid][mid_row] == target:
                        return True
                    if matrix[mid][mid_row] <= target:
                        l = mid_row + 1
                    else:
                        r = mid_row - 1
                print('Hitting early return')
                return False
            elif matrix[mid][0] > target:
                b = mid - 1
            else:
                t = mid + 1

        return False
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = collections.defaultdict(set)
        cols = collections.defaultdict(set)
        sqrs = collections.defaultdict(set)

        for i in range(len(board)):
            for j in range(len(board[i])):
                num = board[i][j]
                if num == '.':
                    continue
                if (num in rows[i] or
                    num in cols[j] or
                    num in sqrs[(i // 3, j // 3)]
                ):
                    return False
                rows[i].add(num)
                cols[j].add(num)
                sqrs[(i // 3, j // 3)].add(num)

        return True

class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        ROWS, COLS = len(matrix), len(matrix[0])

        cache = {}

        for r in range(ROWS -1, -1, -1):
            for c in range(COLS -1, -1, -1):
                right,down,diag = 0,0,0
                if r+1 < ROWS:
                    down = cache[(r+1,c)]
                if c+1 < COLS:
                    right = cache[(r,c+1)]
                if r+1 < ROWS and c+1 < COLS:
                    diag = cache[(r+1,c+1)]

                cache[(r,c)] = 0
                if matrix[r][c] == "1":
                    cache[(r,c)] = 1 + min(down,right,diag)
        
        return max(cache.values()) ** 2
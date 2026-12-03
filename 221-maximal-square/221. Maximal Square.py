class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        ROWS, COLS = len(matrix), len(matrix[0])

        cache = [[0]*(COLS+1) for _ in range(ROWS+1)]
        self.res = 0
        for r in range(ROWS -1, -1, -1):
            for c in range(COLS -1, -1, -1):
                down = cache[r+1][c]
                right = cache[r][c+1]
                diag = cache[r+1][c+1]

                cache[r][c] = 0
                if matrix[r][c] == "1":
                    cache[r][c] = 1 + min(down,right,diag)
                self.res = max(self.res, cache[r][c])
        
        return self.res ** 2
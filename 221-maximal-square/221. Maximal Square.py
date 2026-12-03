class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        ROWS, COLS = len(matrix), len(matrix[0])
        self.res = 0

        cache = {}
        def search(r, c):
            if r == ROWS or c == COLS:
                return 0
            if (r,c) in cache:
                return cache[(r,c)]

            down = search(r+1,c)
            right = search(r,c+1)
            diag = search(r+1,c+1)


            cache[(r,c)] = 0
            if matrix[r][c] == "1":
                cache[(r,c)] = 1 + min(down,right,diag)
            
            self.res = max(self.res, cache[(r,c)] ** 2)
            return cache[(r,c)]

        search(0,0)
        return self.res
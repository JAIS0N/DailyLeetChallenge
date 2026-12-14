class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        # down[r][c] = max height of a normal pyramid with apex at (r, c)
        down = [[0] * n for _ in range(m)]
        # up[r][c] = max height of an inverse pyramid with apex at (r, c)
        up = [[0] * n for _ in range(m)]

        total = 0

        # 1. Normal pyramids: apex is topmost cell, so iterate bottom-up
        for r in range(m - 1, -1, -1):
            for c in range(n):
                if grid[r][c] == 1:
                    if r + 1 < m:
                        left = down[r + 1][c - 1] if c - 1 >= 0 else 0
                        mid = down[r + 1][c]
                        right = down[r + 1][c + 1] if c + 1 < n else 0
                        down[r][c] = 1 + min(left, mid, right)
                    else:
                        down[r][c] = 1

                    if down[r][c] > 1:
                        total += down[r][c] - 1

        # 2. Inverse pyramids: apex is bottommost cell, so iterate top-down
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    if r - 1 >= 0:
                        left = up[r - 1][c - 1] if c - 1 >= 0 else 0
                        mid = up[r - 1][c]
                        right = up[r - 1][c + 1] if c + 1 < n else 0
                        up[r][c] = 1 + min(left, mid, right)
                    else:
                        up[r][c] = 1

                    if up[r][c] > 1:
                        total += up[r][c] - 1

        return total
        
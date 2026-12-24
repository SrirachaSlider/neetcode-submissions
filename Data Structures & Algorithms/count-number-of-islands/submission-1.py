class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # run dfs, keep a set of seen items of index (i, j)
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        ROWS, COLS = len(grid), len(grid[0])
        islands = 0

        def dfs(r, c):
            if (r < 0 or c < 0 or r >= ROWS or
                c >= COLS or grid[r][c] == "0"
            ):
                return

            grid[r][c] = "0"
            for dr, dc in directions:
                dfs(r + dr, c + dc)

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    dfs(r, c)
                    islands += 1

        return islands
        '''
        ROWS, COLS = len(grid), len(grid[0])
        islands = 0
        seen = set()
        def dfs(i, j):
            if i < 0 or i >= ROWS or j < 0 or j >= COLS or (i, j) in seen or grid[i][j] == '0':
                return
            seen.add((i, j))
            for dr, dc in (0, 1), (1, 0), (-1, 0), (0, -1):
                dfs(dr + i, dc + j)
            

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == '1' and (i,j) not in seen:
                    dfs(i, j)
                    islands += 1
        return islands
        '''
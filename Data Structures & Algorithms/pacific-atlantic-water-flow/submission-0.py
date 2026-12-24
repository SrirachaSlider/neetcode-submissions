class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        pac, atl = set(), set()
        cells = []
        def dfs(i, j, visited, prev):
            if (i, j) in visited or i < 0 or i >= ROWS or j < 0 or j >= COLS or heights[i][j] < prev:
                return
            visited.add((i, j))
            for dr, dc in directions:
                dfs(i + dr, j + dc, visited, heights[i][j])
                
            
            

        for i in range(ROWS):
            dfs(i, 0, pac, heights[i][0])
            dfs(i, COLS - 1, atl, heights[i][COLS - 1])
        
        for i in range(COLS):
            dfs(0, i, pac, heights[0][i])
            dfs(ROWS - 1, i, atl, heights[ROWS - 1][i])
        
        for i in range(ROWS):
            for j in range(COLS):
                if (i, j) in pac:
                    if (i, j) in atl:
                        cells.append([i, j])
        return cells
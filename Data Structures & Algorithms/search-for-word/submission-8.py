class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        #dfs through the word
        seen = set()
        def dfs(i, j, k):
            if board[i][j] != word[k]:
                return False
            if k == len(word) - 1:
                return True
            seen.add((i, j))
            row, col = i, j
            for dr, dc in (0, 1), (0, -1), (1, 0), (-1, 0):
                drow = row + dr
                dcol = col + dc
                if 0 <= drow < len(board) and 0 <= dcol < len(board[0]) and (drow, dcol) not in seen:
                    if dfs(drow, dcol, k + 1):
                        return True
            seen.remove((i, j))
            return False
                
                

        for i in range(len(board)):
            for j in range(len(board[0])):
                if dfs(i, j, 0):
                    return True
                seen.clear()
        return False
        '''
        visited = [] # tuple of location, if checked, dont go back
        buildWord = ''
        for i in range(len(board)):
            for j in range(len(board[0])):
                stack = []
                if board[i][j] == word[0]:
                    stack.append((i, j))
                visited = [(i, j)]
                built = 0
                while stack:
                    row, col = stack.pop()
                    built += 1
                    for dr, dc in (0, 1), (1, 0), (0, -1), (-1, 0):
                        drow, dcol = row + dr, col + dc
                        if 0 <= drow < len(board) and 0 <= dcol < len(board[0]):
                            if word[built] == board[drow][dcol] and (drow, dcol) not in visited:
                                built += 1
                                if built == len(word):
                                    return True
                                visited.append((drow, dcol))
                                stack.append((drow, dcol))
        return False
        '''
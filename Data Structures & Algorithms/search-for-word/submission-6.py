class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        res = False
        visited = set()
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        def dfs(i, j, path):
            nonlocal res

            if len(path) == len(word):
                res = True
                return

            if i < 0 or i >= len(board):
                return

            if j < 0 or j >= len(board[0]):
                return

            if (i, j) in visited:
                return

            if res or board[i][j] != word[len(path)]:   # CHANGE 1: stop on wrong letter
                return

            visited.add((i, j))                         # CHANGE 2: mark the current cell,
            path.append(board[i][j])                    #           once, before the loop

            for dr, dc in directions:
                dfs(i + dr, j + dc, path)

            path.pop()                                  # undo once, after the loop
            visited.remove((i, j))

        for r in range(len(board)):                     # CHANGE 3: try every start
            for c in range(len(board[0])):
                dfs(r, c, [])

        return res
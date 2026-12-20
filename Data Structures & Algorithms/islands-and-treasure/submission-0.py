from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        queue = deque()

        INF = 2147483647

        ROWS = len(grid)
        COLS = len(grid[0])

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    queue.append((r, c))

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        while queue:
            r, c = queue.popleft()

            for dr, dc in directions:
                new_r = r + dr
                new_c = c + dc

                if not (0 <= new_r < ROWS and 0 <= new_c < COLS):
                    continue
                
                if grid[new_r][new_c] == INF:
                    grid[new_r][new_c] = 1 + grid[r][c]
                    queue.append((new_r, new_c))

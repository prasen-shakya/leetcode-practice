from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque()

        max_minute = 0
        fresh = 0

        ROWS = len(grid)
        COLS = len(grid[0])

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    queue.append((r, c))
        
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        while fresh > 0 and queue:
            length = len(queue)
            for i in range(length):
                r, c = queue.popleft()

                for dr, dc in directions:
                    new_r = r + dr
                    new_c = c + dc

                    if not (0 <= new_r < ROWS and 0 <= new_c < COLS):
                        continue
                    
                    if grid[new_r][new_c] == 1:
                        grid[new_r][new_c] = 2
                        fresh -= 1

                        queue.append((new_r, new_c))
            max_minute += 1


        return fresh > 0 and -1 or max_minute


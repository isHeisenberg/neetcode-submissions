from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        queue = deque()
        
        # in queue metto tutte le rot
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r,c,0)) 
            
        time = 0
        while queue:
            r, c, t = queue.popleft()
            for dr, dc in directions:
                row, col = r + dr, c + dc
                if (row in range(rows) and 
                    col in range(cols) and
                    grid[row][col] == 1):
                    grid[row][col] = 2
                    queue.append((row, col, t+1))
                    time = t+1
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    return -1
        return time






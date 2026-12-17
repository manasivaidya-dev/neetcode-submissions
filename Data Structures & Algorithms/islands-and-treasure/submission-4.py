from collections import deque
import math
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid)
        cols = len(grid[0])

        direction = [(0,1), (1,0), (-1,0), (0,-1)]
        q = deque()
        seen = set()
        #-1 = water, 0= treasure

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 0:
                    q.append((row,col,0)) #row, col, dist
        
                while q:
                    r,c,dist = q.popleft()
                    for dirs in direction:
                        nr, nc = r+dirs[0], c+dirs[1]
                        if nr >= 0 and nr < rows and nc >= 0 and nc < cols and (nr,nc) not in seen:
                            if grid[nr][nc] == -1:
                                continue
                            elif grid[nr][nc] != 0 and grid[nr][nc] != -1:
                                if dist + 1 < grid[nr][nc]:
                                    grid[nr][nc] = dist + 1
                                    q.append((nr,nc,dist+1))
                            
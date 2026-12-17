from collections import deque 

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        direction = [(0,1), (1,0), (-1,0), (0,-1)]

        q = deque()

        island = 0
        #no visited set - once visisted mark as 0

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == "1":
                    q.append((row,col))
                    island += 1
                    grid[row][col] = "0"
                while q:
                    r,c = q.popleft()
                    for dirs in direction:
                        nr, nc = r+dirs[0], c+dirs[1]
                        if nr >= 0 and nr < rows and nc >= 0 and nc < cols and grid[nr][nc] =="1":
                            q.append((nr,nc))
                            grid[nr][nc] = "0"
        
        return island





        
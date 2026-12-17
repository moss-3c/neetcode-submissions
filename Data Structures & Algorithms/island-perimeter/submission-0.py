class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
         # go through grid
         # add num borders touching water
         # 0=water, 1=ladn
        perim = 0

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 1: # only count if cell is land
                    # if left edge=water:
                    if j == 0 or grid[i][j-1] == 0: 
                        perim += 1
                    # if right edge=water
                    if j == len(grid[i]) - 1 or grid[i][j+1] == 0: 
                        perim += 1
                    # top edge
                    if i == 0 or grid[i-1][j] == 0:
                        perim += 1
                    # bottom
                    if i == len(grid) - 1 or grid[i+1][j] == 0:
                        perim += 1

        # perim = 7
        # i=1, j=0
        
        return perim
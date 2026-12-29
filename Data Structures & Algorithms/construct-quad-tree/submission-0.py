"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        # takes pos of origin + size of subquadr and makes a node/tree correspossbindg to that
        def dfs(n, r, c): #r,c = origin coordin, # n=len of subqu
            # ARE THEY THE SAME
            allSame = True
            for i in range(n):
                for j in range(n):
                    if grid[r][c] != grid[r+i][c+j]:
                        allSame = False
                        break
            # base case: they are the same
            # ie. dont need leaf
            if allSame:
                return Node(grid[r][c], True) # no children params = all children null
            
            #-----------
            
            # they are not the same...
            n = n // 2 # len of subgrids is halved > use to calc subgrid offset
            # make children
            topleft = dfs(n, r, c)
            topright = dfs(n, r, c+n)
            bottomleft = dfs(n, r+n, c)
            bottomright = dfs(n, r+n, c+n)

            # return node w/children
            return Node(False, False, topleft, topright, bottomleft, bottomright)
                                # ^ not a leaf
                        # ^ val can be whatever
        
        return dfs(len(grid), 0, 0)
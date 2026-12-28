# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = collections.deque()
        q.append(root)

        res = [] # arr of sublvl

        while q:
            sublvl = []
            for _ in range(len(q)):
                # get sublvl nodes + add children
                node = q.popleft()
                if node: # can be none. bc not checking if child exists when we add it
                    sublvl.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
                
            if sublvl: 
                res.append(sublvl) # in case the level has no nodes lol
        
        return res

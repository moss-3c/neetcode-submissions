# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # sum of heights of both its children
        # max(sum of heights of both its children)

        maxHeight = 0

        def dfs(root): # return sum(heights of children)
            nonlocal maxHeight

            if not root:
                return 0
            
            left = dfs(root.left)
            right = dfs(root.right)
            maxHeight = max(maxHeight, left + right) # update global
            ownHeight = max(left, right) + 1

            return ownHeight
        
        dfs(root)
        
        return maxHeight

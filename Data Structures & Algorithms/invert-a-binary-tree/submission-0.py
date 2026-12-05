# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root: # if curr node is null, return null
            return None
        
        # swap pointers
        root.left, root.right = root.right, root.left

        self.invertTree(root.left) # dfs left child
        self.invertTree(root.right) # dfs right child
        return root # return curr node (now inverted)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        is_bal = True

        def dfs(root): # return left,right,own
            if not root:
                return 0
            
            left = dfs(root.left) # height of left child
            right = dfs(root.right) # height of right child

            nonlocal is_bal
            if abs(left - right) > 1:
                is_bal = False

            return max(left, right) + 1 # return own height
        
        dfs(root)

        return is_bal


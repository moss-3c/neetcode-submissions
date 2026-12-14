# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:

        def dfs(root, sum):
            if not root: 
                return False # don't count this

            # update sum w/curnode
            sum += root.val

            # if its a leafe node
            if not root.left and not root.right:
                # then can check if sum matches?
                return sum == targetSum
            
            # if it it's an intermediate
            left = dfs(root.left, sum)
            right = dfs(root.right, sum)
            return left or right

        
        exists = dfs(root, 0)

        return exists
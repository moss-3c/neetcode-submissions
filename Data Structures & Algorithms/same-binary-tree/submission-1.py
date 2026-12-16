# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # no helper recursive func
        # just recurse the main func

        if not p and not q:
            return True
        
        # if only 1 is null or values don't match
        if not p or not q or p.val != q.val:
            return False

        # this function itself will compare the roots
        # then once it compare the roots, we manually check if the left and right subtrees are the same
        return (self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right))
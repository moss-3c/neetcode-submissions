# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        p_val = []
        q_val = []

        is_equal = True

        def isSame(p, q):
            
            # both are null
            if not p and not q:
                return

            
            nonlocal is_equal
            if not is_equal: # if the tree is found to not match alr
                return

            # if one is null and other isnot
            # if values don't match
            if p is None or q is None or p.val != q.val:
                is_equal = False
                return 
            
            isSame(p.left, q.left)
            isSame(p.right, q.right)
                
                
        isSame(p, q)
        
        return is_equal

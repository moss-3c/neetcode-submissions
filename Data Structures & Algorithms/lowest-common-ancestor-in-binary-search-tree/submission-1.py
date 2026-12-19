# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        pv, qv = p.val, q.val
        curr = root

        while curr:
            rv = curr.val
            if pv < rv and qv < rv: # both on left
                curr = curr.left
            elif pv > rv and qv > rv: # both on right
                curr = curr.right 
            else:
                # there is a split (or cur is p or q)
                return curr
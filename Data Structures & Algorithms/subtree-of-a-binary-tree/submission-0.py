# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # 1 2 4 6 5 3
        # 2 4 5
        # dfs it

        def isSame(root, subRoot): # assume true before false
            if not root and not subRoot: # if they both dont exist
                return True
            if not root or not subRoot: # if only one exists
                return False
            if root.val != subRoot.val: # val don't match
                return False 

            # matches so far > check children
            left = isSame(root.left, subRoot.left)
            right = isSame(root.right, subRoot.right)

            # one false -> mismtach 
            return left and right

            
        # assume false before true
        def dfs(root):
            if not root:
                return False 

            nonlocal subRoot 
            matchFound = isSame(root, subRoot)
            if matchFound:
                return True
            else:
                left = dfs(root.left)
                right = dfs(root.right) # not found -> keep searching
                return left or right # even one match -> true

        return dfs(root)
        
      
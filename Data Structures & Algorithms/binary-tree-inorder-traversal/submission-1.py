# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # iteratively
        res = []
        stack = []
        cur = root

        while stack or cur:
            while cur: # move left as much as possible
                stack.append(cur)
                cur = cur.left
            # exit loop = curr must be null
            cur = stack.pop()
            res.append(cur.val)

            # move right once
            cur = cur.right

            # loop will repeat if inorder traversal

                
        
        return res

            
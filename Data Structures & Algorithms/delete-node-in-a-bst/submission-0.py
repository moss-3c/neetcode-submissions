# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        # deletes a key from root and returns root of updated subtr
        if not root:
            return root

        if key > root.val:
            # in case the right node itself gets deleted
            root.right = self.deleteNode(root.right, key)
        elif key < root.val:
            root.left = self.deleteNode(root.left, key)
        else: # key found
            # key node has only 1 child
            if not root.right:
                return root.left
            elif not root.left:
                return root.right
            else:
                cur = root.right
                while cur.left:
                    cur = cur.left
                # cur=successor now
                root.val = cur.val # replace value
                # delete successor from right subt
                root.right = self.deleteNode(root.right, cur.val)
            
        return root
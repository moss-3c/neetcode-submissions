# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        # bfs last node of each level
        res = []
        q = collections.deque()
        q.append(root)

        while q:
            qLen = len(q)
            # for each level
            node = None
            for i in range(qLen):
                node = q.popleft() # add next level
                if node.left: q.append(node.left)
                if node.right: q.append(node.right)
            
            # after loop, node=last node of level
            res.append(node.val)
        
        return res
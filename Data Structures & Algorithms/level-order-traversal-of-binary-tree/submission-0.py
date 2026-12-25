# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        q = collections.deque()
        q.append(root) # without this it'll skip loop oops

        while q:
            qLen = len(q)
            level = [] # nodes of that level

            for _ in range(qLen):
                node = q.popleft()
                
                # add node's children to q
                if node:
                    level.append(node.val)
                    q.append(node.left)
                    q.append(node.right) # children could b null. thats why check "if node:"
            
            if level: 
                res.append(level) # what if all children were null? "if level:"
        
        return res
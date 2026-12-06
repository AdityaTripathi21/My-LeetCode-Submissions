"""# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

Given the root of a binary tree, return the level order traversal of its nodes' values. (i.e., from left to right, level by level).

Input: root = [3,9,20,null,null,15,7]
Output: [[3],[9,20],[15,7]]

use bfs, use a deque"""

class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]: # type: ignore
        if root is None:
            return []
 
        q = deque([root]) # type: ignore
        res = []
        
        while q:
            deq_len = len(q)
            level = []
            for i in range(deq_len):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
                level.append(node.val)
            res.append(level)
        
        return res
                

        
"""# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

Given the root of a binary tree, return its maximum depth.

A binary tree's maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.

root = [3,9,20,null,null,15,7]
Output: 3"""

class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:   # type: ignore
        def helper(root):
            if root is None:
                return 0
            return 1 + max(helper(root.left), helper(root.right))
        
        return helper(root)

        
"""# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

Given the roots of two binary trees p and q, write a function to check if they are the same or not.

Two binary trees are considered the same if they are structurally identical, and the nodes have the same value.

for two nodes, if they're both None, return True. """

class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:   # type: ignore
        def helper(p, q):
            if not p and not q:
                return True
            if p and q:
                if p.val == q.val:
                    return helper(p.left, q.left) and helper(p.right, q.right)
                else:
                    return False
            else:
                return False
                

        return helper(p, q)
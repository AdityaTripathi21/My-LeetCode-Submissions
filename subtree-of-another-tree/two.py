"""# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


Given the roots of two binary trees root and subRoot, return true if there is a subtree of root with the same structure and node values of subRoot and false otherwise.

A subtree of a binary tree tree is a tree that consists of a node in tree and all of this node's descendants. The tree tree could also be considered as a subtree of itself.

can't just blindly check if the two trees are equal, need to check it from every node"""

class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:   # type: ignore
        def helper(r, s):
            if not r and not s:
                return True
            if (r and not s) or (s and not r):
                return False
            
            if r.val == s.val:
                return helper(r.left, s.left) and helper(r.right, s.right)
            else:
                return False
        
        def dfs(r):
            if r is None:
                return False

            if helper(r, subRoot):
                return True
            
            return dfs(r.left) or dfs(r.right)
        
        return dfs(root)
        
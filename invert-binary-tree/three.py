"""# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

Given the root of a binary tree, invert the tree, and return its root.
basically just switch left and right subtrees
for any subtree (l n r) -> (r n l)
use dfs """

class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None: # type: ignore
        def helper(root):
            if root is None:
                return None

            temp = root.left
            root.left = root.right
            root.right = temp
            helper(root.left)
            helper(root.right)
        
        helper(root)
        return root
            
        
        
"""# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

Given the root of a binary search tree, and an integer k, return the kth smallest value (1-indexed) of all the values of the nodes in the tree.

in order traversal of a BST is sorted in ascending order."""


class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:    # type: ignore
        count = [k]
        ans = [0]

        def dfs(node):
            if not node:
                return 
            
            dfs(node.left)
            if count[0] == 1:
                ans[0] = node.val
            
            count[0] = count[0] - 1
            dfs(node.right)

        dfs(root)
        return ans[0]

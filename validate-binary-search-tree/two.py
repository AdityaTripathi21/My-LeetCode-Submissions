# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:    # type: ignore
        def helper(r, left, right):
            if r is None:
                return True
            
            if r.val > left and r.val < right:
                return helper(r.left, left, r.val) and helper(r.right, r.val, right)
            else:
                return False 
        
        return helper(root, -inf, inf) # type: ignore
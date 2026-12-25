# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        res = 0
        def helper(root, count):
            nonlocal res
            if root == None:
                return
            count += 1
            res = max(res, count)
            helper(root.left, count)
            helper(root.right, count)
        helper(root, 0)
        return res
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        print(root.val)
        if root is None:
            return 0
        if root.left is None and root.right is None:
            return max(root.val, 0)
        leftVal = self.maxPathSum(root.left) if root.left is not None else 0
        rightVal = self.maxPathSum(root.right) if root.right is not None else 0

        if leftVal + root.val < rightVal and leftVal + root.val < 0:
            return self.maxPathSum(root.right)
        elif rightVal + root.val < leftVal and  rightVal + root.val < 0:
            return self.maxPathSum(root.left)
        else:
            return leftVal + rightVal + root.val



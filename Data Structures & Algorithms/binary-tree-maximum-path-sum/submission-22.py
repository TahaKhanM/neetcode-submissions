# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode], depth=1) -> int:

        if root is None:
            return 0
        if root.left is None and root.right is None:
            if depth == 1:
                return root.val
            return max(root.val, 0)
        leftVal = self.maxPathSum(root.left, 1) if root.left is not None else 0
        rightVal = self.maxPathSum(root.right, 1) if root.right is not None else 0
        
        if leftVal + root.val < rightVal and leftVal + root.val < 0 and leftVal <= rightVal and rightVal >= root.val and root.right is not None:
            return self.maxPathSum(root.right, 1)
        elif rightVal + root.val < leftVal and  rightVal + root.val < 0 and root.left is not None and leftVal >= root.val:

            return self.maxPathSum(root.left, 1)
        else:
            leftVal = self.maxPathSum(root.left, 2) if root.left is not None else 0
            rightVal = self.maxPathSum(root.right, 2) if root.right is not None else 0
            return leftVal + rightVal + root.val



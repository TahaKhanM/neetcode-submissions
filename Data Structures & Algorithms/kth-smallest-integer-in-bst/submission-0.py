# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = 1
        def dfs(parent, node, j):
            nonlocal count
            print(node.val, count)
            if node.left is not None:
                x = dfs(node, node.left, j)
                if x != -1:
                    return x
            
            if count == k:
                return node.val

            count += 1

            if node.right is not None:
                return dfs(node, node.right, j + 2)
            
            return -1
            
        return dfs(None, root, 1)

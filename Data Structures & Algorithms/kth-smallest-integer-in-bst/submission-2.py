class Solution:
    def kthSmallest(self, root, k):
        def dfs(node):
            nonlocal k

            if not node:
                return None

            result = dfs(node.left)

            if result is not None:
                return result

            k -= 1

            if k == 0:
                return node.val

            return dfs(node.right)

        return dfs(root)
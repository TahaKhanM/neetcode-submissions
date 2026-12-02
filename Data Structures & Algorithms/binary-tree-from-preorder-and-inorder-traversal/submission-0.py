# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if len(preorder) == 0:
            return None
        def buildTree(root, po, io):

            if len(io) == 0:
                return None
            elif len(io) == 1:
                return TreeNode(io[0])
            print(po, io)
            rootI = io.index(po[0])
            
            root = TreeNode(io[rootI])
            poIndex = po.index(io[rootI - 1]) + 1

            root.left = buildTree(root, po[1:poIndex], io[:rootI])
            root.right = buildTree(root, po[poIndex:], io[rootI+1:])

            return root
        
        return buildTree(None, preorder, inorder)


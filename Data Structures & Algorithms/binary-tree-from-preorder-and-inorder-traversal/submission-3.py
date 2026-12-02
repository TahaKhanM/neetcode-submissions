# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        ioDict = {x: i for x, i in zip(inorder, list(range(len(inorder))))}
        print(ioDict)
        def buildTree(root, po, io):
            print(root.val if root is not None else None, po, io)
            if io[1] - io[0] < 0:
                return None
            elif io[1] - io[0] == 0:
                return TreeNode(inorder[io[0]])

            rootI = ioDict[preorder[po[0]]]
            
            root = TreeNode(inorder[rootI])
            poIndex = rootI

            root.left = buildTree(root, (po[0]+1, poIndex), (io[0], rootI-1))
            root.right = buildTree(root, (poIndex+ 1, po[1]), (rootI+1, io[1]))

            return root
        
        return buildTree(None, (0, len(preorder) - 1), (0, len(preorder) - 1))


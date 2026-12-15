# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.mdiam=0
        def depth(node):
            if node is None:
                return 0
            left=depth(node.left)
            right=depth(node.right)
            diam=left+right
            self.mdiam=max(self.mdiam,diam)
            return 1+max(left,right)
            
        depth(root)
        return self.mdiam

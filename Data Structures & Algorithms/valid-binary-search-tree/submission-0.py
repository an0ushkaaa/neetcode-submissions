class Solution:
    def isValidBST(self, root):
        res = []

        def inorder(node):
            if node is None:
                return

            inorder(node.left)
            res.append(node.val)
            inorder(node.right)

        inorder(root)

        for i in range(1, len(res)):
            if res[i] <= res[i-1]:
                return False

        return True
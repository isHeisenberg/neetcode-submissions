# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.massimo = 0

        def dfs(root):
            if not root:
                return 0

            r = dfs(root.right)
            l = dfs(root.left)
            self.massimo = max(self.massimo, r+l)
            return 1 + max(l, r)

        dfs(root)
        return self.massimo
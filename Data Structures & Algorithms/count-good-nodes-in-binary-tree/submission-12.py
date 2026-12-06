# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.counter = 0
        def dfs(root, massimo):
            if not root:
                return None

            if root.val >= massimo:
                self.counter += 1

            massimo = max(massimo, root.val)

            dfs(root.right, massimo)
            dfs(root.left, massimo)

        dfs(root, -101)
        return self.counter

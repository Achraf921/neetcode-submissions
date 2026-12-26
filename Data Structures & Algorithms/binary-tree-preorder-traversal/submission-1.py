# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:

        res = []

        def preorder(node):
            nonlocal res
            res.append(node.val)
            if node.left:
                preorder(node.left)
            if node.right:
                preorder(node.right)
        if not root: return res
        preorder(root)
        return res
        
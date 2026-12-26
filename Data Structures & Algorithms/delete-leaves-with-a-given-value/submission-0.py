# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
        # we pretty much need to do a sort of post-order dfs here right

        def postorder_removal(node):
            #left
            if node.left:
                if node.left.left or node.left.right: # left ain't a leaf
                    postorder_removal(node.left)
                if not node.left.left and not node.left.right and node.left.val == target:
                        node.left = None
            #right
            if node.right:
                if node.right.left or node.right.right: # left ain't a leaf
                    postorder_removal(node.right)
                if not node.right.left and not node.right.right and node.right.val == target:
                        node.right = None
                #we can't really remove ourselves
        postorder_removal(root)
        if root.left is None and root.right is None and root.val == target: return None
        return root





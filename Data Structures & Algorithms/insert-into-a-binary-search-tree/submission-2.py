# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        def insert(node):
            if val<node.val:
                if node.left:
                    insert(node.left)
                else:
                    node.left = TreeNode(val=val)
            else: # assuming all unique values
                if node.right:
                    insert(node.right)
                else:
                    node.right = TreeNode(val=val)
        if root is None: return TreeNode(val=val)
        insert(root)
        return root
        
        
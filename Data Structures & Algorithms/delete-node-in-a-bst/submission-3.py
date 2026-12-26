# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        # we need to rugpull the leaf to not trigger any node removal

        def delete(node, key):
            if node is None: return None
            if key < node.val:
                node.left = delete(node.left, key)
                return node
            elif key > node.val:
                node.right = delete(node.right, key)
                return node
            else:
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left
                res = node.right
                while res.left:
                    res=res.left # so it is both larger than everything in the left subtree
                    # and smaller than everything in the new right subtree
                node.val = res.val
                node.right = delete(node.right, node.val) # to go delete that leaf we pulled
                return node

        delete(root, key)
        return delete(root, key)

                
          
        
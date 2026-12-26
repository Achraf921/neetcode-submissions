# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        # so here like house robber, this is a take/skip reccurence on node position
        # here this is a binary reccurence since all vals are positive

        memo = {}

        def rob_tree(node):
            if node is None: return 0
            if node in memo: return memo[node]
            take = node.val
            if node.left is not None and node.left.left is not None:
                take+=rob_tree(node.left.left)
            if node.left is not None and node.left.right is not None:
                take+=rob_tree(node.left.right)
            if node.right is not None and node.right.left is not None:
                take+=rob_tree(node.right.left)
            if node.right is not None and node.right.right is not None:
                take+=rob_tree(node.right.right)
            # skipping the immediate layer
            skip = rob_tree(node.left) + rob_tree(node.right)
            best = max(take,skip)
            memo[node]=best
            return best
        
        return rob_tree(root)

        
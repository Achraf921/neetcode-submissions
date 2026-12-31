class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:

        memo = {}
        h,w = len(grid), len(grid[0])
        def search(i,j):
            if i<0 or i>=h or j<0 or j>=w: return float('+inf') # not a path
            if i==h-1 and j==w-1: return grid[i][j] # base case
            if (i,j) in memo: return memo[(i,j)]

            bottom = grid[i][j]+search(i+1,j)
            right = grid[i][j]+search(i,j+1)
            res = min(bottom, right)
            memo[(i,j)]=res
            return res
        
        return search(0,0)
        
class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        # there is two ways to get into a cell

        
        h,w = len(obstacleGrid), len(obstacleGrid[0])
        memo = {}
        def search(i,j):
            if (i,j) in memo: return memo[(i,j)]
            if i<0 or i>=h or j<0 or j>=w or obstacleGrid[i][j]==1: return 0
            if i==h-1 and j==w-1: return 1

            res = 0
            res += search(i+1,j) #bottom
            res += search(i,j+1) # right
            memo[(i,j)]=res
            return res
        
        return search(0,0)
        
class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        h,w = len(grid), len(grid[0])
        def dfs(i,j):
            if grid[i][j]==0 or grid[i][j]==-1: return 0
            grid[i][j]=-1
            acc=0
            for y, x in [[i+1,j],[i-1,j],[i,j+1],[i,j-1]]:
                    if y<0 or y>=h or x<0 or x>=w or grid[y][x]==0:
                        acc+=1
                    elif grid[y][x]==-1: continue
                    else:
                        acc+=dfs(y,x)
            return acc
        
        sol=0
        for u in range(h):
            for v in range(w):
                if grid[u][v]==1:
                    sol+=dfs(u,v)
                    break
        return sol

        
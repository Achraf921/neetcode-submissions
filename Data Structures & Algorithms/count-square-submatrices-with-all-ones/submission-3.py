class Solution:
    def countSquares(self, matrix: List[List[int]]) -> int:
        h, w = len(matrix), len(matrix[0])
        memo = {}

        def memo_search(i,j):
            if (i,j) in memo: return memo[(i,j)]
            if i<0 or i>=h or j<0 or j>=w: return 0
            if matrix[i][j]==0: return 0
            sol = 1 + min(memo_search(i,j-1),memo_search(i-1,j-1), memo_search(i-1,j))
            memo[(i,j)] = sol
            return sol
        
        res=0
        for y in range(h):
            for x in range(w):
                res+=memo_search(y,x)
        return res

        

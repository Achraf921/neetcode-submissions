class Solution:
    def totalNQueens(self, n: int) -> int:
        # no queens can sit on the same row, columns get blocked
        # either through diagonal or straight movement, hence we need to pass
        # a mask too
        # we could work with 1D mask if we distinguish the following:
        # 0: free
        # 1: column induced block : static
        # 2: left diagonal induced block: dynamic
        # 3: right diagonal induced block: dynamic
        # 4: bidirectional mask
        # this creates up to 7 scenarios as we could also have straight + diagonal
        # and all kinds of blocks perhaps 1D maskpassing is not the bes approach and we 
        # could just work with a 2D mask and check our two diagnoals, and column
        # which is per call O(3n) and adds up exponentionally which is expected 
        # for backtracking

        # 0: no queen, 1: queen

        def rec_nqueens(i, mask):
            if i==n: return 1
            acc = 0
            for k in range(n):
                # we need to check if the call is legal first
                skip = False
                for j in range(0,i): # col
                    if mask[j][k]==1: skip=True # col
                    cl = k-(i-j)
                    cr = k+(i-j)
                    if cl>=0 and mask[j][cl]==1: skip=True # left
                    if cr<n and mask[j][cr]==1: skip=True
                if skip: continue
                # otherwise the placement is legal and we add our queen and count
                mask[i][k]=1
                acc += rec_nqueens(i+1,mask)
                mask[i][k]=0
            return acc

        initmask = [[0]*n for _ in range(n)]
        return rec_nqueens(0,initmask)

        #O(n^2) space, O(2^n) time
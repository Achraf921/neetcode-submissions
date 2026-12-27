class NumMatrix:
    def row_sum(self,i,j):
        return (self.recs[(i,j)] if (i,j) in self.recs else 0) - (self.recs[(i-1,j)] if (i-1,j) in self.recs else 0) 

    def __init__(self, matrix: List[List[int]]):
        self.matrix = matrix 
        # then I guess if we want O(1) we should pre-compute all rectangles
        # which is pretty expensive O(n^4), some of the work is kind of being re-done 
        # apparently, we do all top leftmost cell seeded rectangles, and then 
        # we use inclusion-exclusion to isolate 

        self.recs = {}
        
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                res = matrix[i][j] + self.row_sum(i,(j-1))
                if (i-1,j) in self.recs: res+= self.recs[(i-1,j)]
                self.recs[(i,j)] = res

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        larger = self.recs[(row2, col2)]
        # two recs, add the overlap
        if (row1-1, col2) in self.recs:
            larger -= self.recs[(row1-1, col2)]
        if (row2, col1-1) in self.recs:
            larger -= self.recs[(row2, col1-1)]
        if (row1-1, col2) in self.recs and (row2, col1-1) in self.recs: # to remove overlap
            larger+= self.recs[(row1-1, col1-1)]
        return larger
        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)
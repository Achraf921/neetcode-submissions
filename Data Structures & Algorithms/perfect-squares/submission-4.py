class Solution:
    def numSquares(self, n: int) -> int:
       # ok so here, this looks a lot like the change-making problem
       # where greedily taking the largest perfect square inferior to us 
       # may be detrimental, and it is not really hard to see how
       # hence here, let's spark our "list of coins" and similarly, 
       # do a take/skip DP and see which one minimizes

        squares = []
        counter = 1
        while counter*counter<=n:
            squares.append(counter*counter)
            counter+=1
        # let's add a set of all sub-squares to improve speed when we hit perfect squares
        perf = set()
        for c in squares:
            perf.add(c)

        memo = {} # number of squares it takes it takes

        def skip_or_take(n):
            if n in perf: return 1 # it is already a perfect square
            if n in memo: return memo[n]
            best_split = float('+inf')

            for sq in squares: # should roll from 1 to largest_square smaller than n
                if sq>n: break
                cur = 1 + skip_or_take(n-sq)
                if cur < best_split: best_split = cur
            memo[n] = best_split
            return best_split
        
        return skip_or_take(n)

            








        
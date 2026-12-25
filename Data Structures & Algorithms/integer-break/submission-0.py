class Solution:
    def integerBreak(self, n: int) -> int:
        # k>=2, going down to k==n is not desirable
        # it is hard though to find a greedy heurisitc here, if we have 30 as n 
        # do we want 10x10x10, or 15*15, or 9*9*9*3, or 8*8*4*4*6
        # it doesn't seem trivial to do the right decision
        # furthermore, for number n, we can split it in n different ways where 
        # a = x and b = n-x for x<n, hence bruteforcing the right split is unthinkable
        # time complexity wise
        # ok right, well, if we go down to the smallest numbers
        # splitting 5 into 3 and 2 increases the product, splitting 4 into 2 and 2 
        # is neutral and splitting 3 into 2 and 1 reduces it, hence 
        # we want to go all the way down to splitting 5s and stop it there right
        # now, the initial split kind of determines up to how many 5s we'll get down
        # the leaves 11 + 14 gives less 5s than 15 + 10, and 5 is not the only number
        # that raises through split and product, so does 6, we should just use 5 as base
        # case, or perhaps 4 as a not-split, furthermore we never want to split into ones
        # let's try to code up the reccurence, since a good split always increases the
        # value we always want to split, but it is just the split we want to maximize on

        memo = {}
        def trial_search(n):
            nonlocal memo
            if n<=4: return n
            if n in memo: return memo[n]
            # we want to find the best split reccursively
            # remember x<n such that a = x, b= n-x
            best_split = -1 # since only positive integers
            for x in range(1,n):
                a = x
                b = n-x
                res = trial_search(a) * trial_search(b)
                if res>best_split: best_split = res
            
            memo[n] = best_split # memoization to save on re-accuring work
            return best_split

        if n==2: return 1
        if n==3: return 2
        return trial_search(n)














        
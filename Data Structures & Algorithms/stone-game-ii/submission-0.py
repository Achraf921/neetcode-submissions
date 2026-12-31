class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        # ok so this is a classical take skip, made 2d with the M variable


        memo = {}
        def search(i,m,isAlice):
            if (i,m, isAlice) in memo: return memo[(i,m,isAlice)]
            # if it is alice turn, we do max, if not we do min
            if i>=len(piles): return 0
            # we must take at least one stone
            best = 0
            if not isAlice: best = float('+inf') # for min to work
            for x in range(1, 2*m+1):
                take = 0
                taken = 0
                for k in range(i,i+x):
                    if k<len(piles):
                        take+=piles[k]
                        taken+=1
                    else: break
                if isAlice:
                    res = take + search(i+taken, max(m,taken), not isAlice)
                    best = max(best, res)
                else:
                    res = search(i+taken, max(m,taken), not isAlice)
                    best = min(best, res)
            
            memo[(i,m, isAlice)] = best
            return best
        
        return search(0,1, True)
                    
            


        
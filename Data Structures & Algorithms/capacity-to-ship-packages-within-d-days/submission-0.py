class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        # ok a trip takes one day we wabt to ship, in order while
        # keeping the right number of days
        # this is pretty myuch the split <=days with the min
        # sub-array weight, we should probably unitlize all days to minimize
        # when the array allows it
        if days>=len(weights): return max(weights)
        # otherwise we need to make convolutions
        # we need to make days convolution
        # we also need to keep the order
        # max(weights) is the bare minimum sum(weights) is the maximum
        # we can then try to slid a kernel of size
        memo = {}
        def trial(cap):
            if cap in memo: return memo[cap]
            d=0
            holder=0
            for i in range(len(weights)):
                if holder+weights[i]<=cap:
                    holder+=weights[i]
                else:
                    d+=1
                    holder = weights[i]
            memo[cap] = (d+1)<=days
            return (d+1)<=days
        
        l,r = max(weights), sum(weights)
        if trial(l): return l
        last = -1
        while l<=r:
            mid = (l+r)//2
            if not trial(mid) and not trial(l): 
                l,r = mid+1,r
            elif trial(mid):
                last = mid
                l,r = l,mid-1
        return last
            


        
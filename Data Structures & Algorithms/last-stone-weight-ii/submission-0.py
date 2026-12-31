class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        # so here we want to make the optimal decisions to either get to no
        # stones left or to min, now here the hard part is how to memoize
        # on keys that are not the input themselves

        # apparently, we can write the final weight as the difference between 
        # the sum of two disjoint sets of stones
        # smallest diff we could get is 0, from that on we basically try everything
        # doing a knapsack to the right split

        # apparently the delta between the sum of the two sets is equivalent to
        # the final stone

        memo = {} # it is the same stones so it is ok to share a memo
        def take_skip(i,rem):
            if (i,rem) in memo: return memo[(i,rem)]
            if i==len(stones):
                if rem==0: return True
                else: return False
            if rem==0: return True
            if rem<0: return False # we just need to know a set exists

            take = take_skip(i+1,+rem-stones[i])
            skip = take_skip(i+1,rem)
            res = take or skip
            memo[(i,rem)] = res
            return res

        for i in range(max(stones)):
            if take_skip(0,(sum(stones)//2)-i): 
                if sum(stones)%2==0: return 2*i 
                else: return 2*i+1 # since the //2 rounds one difference down

        
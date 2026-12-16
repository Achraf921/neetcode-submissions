class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        # ok so we are allowed at most 2 identical as bs or cs
        # next one to another, at most ka as, kb bs, and kc cs
        # this is like a 3 lever problem though
        # as I assume the number of as I can put in also depends on 
        # the number of bs and cs
        # do we want to maximize xx's occurences though ?
        # well if I have the same number of as bs and cs +-1 
        # I can just entangle everyone : abcabcabcabc ...with room for 1
        # we must hence figure out the behavior when one or two outbalance
        # the two others, if I have 6a,3b,3c, I may want to 
        # aabacbac
        # we may want to try to do this greedily on remaining letters with 
        # context window of 2, to not trigger aa, bb, or cc     
        # rule may be you always take the most frequent unless 
        'bbaacbbca' # the greedy approach works, I think adding the constraint 
        # should cut it

        ak, bk, ck =a,b,c
        max_heap=[]
        if ak!=0:
            heapq.heappush(max_heap,[-ak, 'a'])
        if bk!=0:
            heapq.heappush(max_heap,[-bk, 'b'])
        if ck!=0:
            heapq.heappush(max_heap,[-ck, 'c'])
        res=""
        while max_heap:
            cur = heapq.heappop(max_heap)
            if len(res)>=2 and res[-1]==cur[1] and res[-2]==cur[1] and len(max_heap)==0:
                break # we are cooked 
            if len(res)<2 or not (res[-1]==cur[1] and res[-2]==cur[1]):
                res+=cur[1]
                cur[0]+=1
                if cur[0]!=0:
                    heapq.heappush(max_heap, cur)
            else: # we rotate w/ next
                cur2 = heapq.heappop(max_heap)
                res+=cur2[1]
                cur2[0]+=1
                if cur2[0]!=0:
                    heapq.heappush(max_heap,cur2)
                heapq.heappush(max_heap,cur)

        return res
            
        
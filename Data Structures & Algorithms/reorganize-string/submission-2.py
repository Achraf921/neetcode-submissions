class Solution:
    def reorganizeString(self, s: str) -> str:
        # aabb -> abab, aaab, x
        # bbbaaa -> ababab
        # as long as any singular character isn't represented more than n//2 times
        # but we want the re-arrangement, not just possibility
        # well based, on that, if we just periodically alternate it should cut
        # it right ?
        # xxxqqaaaccax, 4x,2q,4a,2c len=12 so there should be an arrangement
        # if I just go over the counts and pick one, well that would fail as 
        # the most repsented ones would cluster at the end
        # perhaps if I build alternating sequences of the most represented ones
        # together, they shold cancel out, here xaxaxaxa gets rid of both
        # and if we had 5x (odd), then we'd have xaxaxaxax which also cancels out
        # just fine, I think we may want to use a heap to count representation
        # cancel out the top one the way we do in break stones, and then push back 
        # the remainder

        counts = [0]*26
        for c in s:
            counts[ord(c)-ord('a')]+=1

        # we also first want to check if it is possible
        for c in counts:
            if c>(len(s)+1)//2: return ""

        
        rep_heap = [] # max heap on frequency
        for i,c in enumerate(counts):
            if c!=0:
                heapq.heappush(rep_heap,[-c, chr(ord('a')+i)])
        res = ""

        # ok apparently the rule is the following and I was considering a wrong 
        # strategy : take the character with highest frequency, unless that one is 
        # the one you just took


        while rep_heap:
            cur = heapq.heappop(rep_heap)
            if res!="" and cur[1]==res[-1]:
                cur2 = heapq.heappop(rep_heap)
                cur2[0]+=1
                res+=cur2[1]
                if cur2[0]!=0:
                    heapq.heappush(rep_heap, cur2)
                heapq.heappush(rep_heap, cur)
            else:
                cur[0]+=1
                res+=cur[1]
                if cur[0]!=0:
                    heapq.heappush(rep_heap, cur)
        
        return res



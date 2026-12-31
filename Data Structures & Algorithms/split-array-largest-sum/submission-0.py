class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        # here the smallest subarray is max(nums) and the largest
        # is sum(nums)
        # hence we just need a way to test our answers and 
        # we should be able to do it in nlogn time
        # since the splits are contiguous, we just need to slide a kernel 
        # and

        # here greeedily filling works with non-negatives
        def trial(limit):
            # actully if we are able to fill up in less than k buckets
            # then k is achievable by further fragmentation
            buckets,i,cur=0,0,0
            while i<len(nums):
                if cur+nums[i]>limit:
                    buckets+=1 # we close the previous bucket
                    cur=nums[i]
                else:
                    cur+=nums[i]
                i+=1
            return (buckets+1)<=k
        
        # now we do the binary search

        l,r=max(nums),sum(nums)
        last_best=r
        if trial(l): return l
        while l<=r:
            mid = (l+r)//2
            if trial(mid):
                l,r = l,mid-1
            else: l,r = mid+1, r
        
        return l
                
        
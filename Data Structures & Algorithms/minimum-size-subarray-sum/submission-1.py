class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        # when doing two-pointers, we always want to look at what happens
        # at the borders moving the right pointer right increments the sum, moving 
        # it left decrements, hence we may just want to walk a two pointers
        # and log the lowest span interval that was superior right ?

        smallest_interval = float('+inf')
        l,r = 0,0
        tot=nums[r]
        while r<len(nums) :
            if tot>=target:
                if r-l+1<smallest_interval: smallest_interval = r-l+1
                # then we want to shrink to see if we still fit
                if l<r:
                    tot-=nums[l]
                    l+=1 # moving the left pointer
                else:
                    return 1 # we won't get anything smaller than 1
            elif tot<target: # we need to move the right pointer first then evaluate
                r+=1
                if r<len(nums):
                    tot+=nums[r]
        
        if smallest_interval == float('+inf'): return 0
        return smallest_interval

            


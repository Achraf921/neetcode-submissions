class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        l, r = 0,len(nums)-1
        # we lowkey want to bound the binary search before it equals
        while l<r:# i.e distinct
            mid = (l+r)//2
            if nums[mid]==target: return mid
            elif nums[mid]<target:
                l,r = mid+1,r
            else: 
                l,r = l, mid-1
            print(l,r,mid)
        
        if l==r:
            if nums[l]<target: return l+1
            else: return l
        else:
            return l
            

      
        
        
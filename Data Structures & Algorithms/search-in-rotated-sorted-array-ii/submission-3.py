class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        # well to get an ordering, we must now where the new head is
        # which is at most O(n), if we want to use binary search in
        # O(log(n))
        # the only way to do better than linear search is hence to find a 
        # way to run binary search without knowing where the head is at
        # perhaps here, we can't really do better than looking for the head
        # and binary serching from there

        i=0
        head = -1
        n = len(nums)
        if n==0: return False
        if n<2: return nums[0]==target
        while i<n-1: # worst case O(n)
            if nums[i]==target: return True # if we get lucky
            if nums[i]>nums[i+1]:# i+1 is the head
                head = i+1
                break
            i+=1
        
        if head==-1: 
            # it either means the array is uniform or it is already ordered
            head=0 # this
        l,r = head,head+(n-1)
        while l<=r:
            mid = (l+r)//2
            if nums[mid%n]==target: return True
            elif nums[mid%n]>target: l,r = l,mid-1
            else: l,r = mid+1, r
        return False
                
        
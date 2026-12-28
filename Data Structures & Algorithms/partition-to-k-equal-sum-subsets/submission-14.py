class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        totsum = sum(nums)
        if totsum%k!= 0: return False

        target = totsum//k
        nums.sort(reverse=True) # to get the largest ones out the way first
        if nums[0]>target: return False
        def backtrack_search(arr,i):
            if i==len(nums):
                for num in arr:
                    if num!=target: return False
                return True
            for j in range(len(arr)):
                if arr[j]==target: continue
                if arr[j]+nums[i]>target: continue
                arr[j]+=nums[i]
                res = backtrack_search(arr,i+1)
                if res: return True
                arr[j]-=nums[i]
                if arr[j]==0: break # since there is no notion of order, working with one 
                # empty bucket is equivalent to what we would do in the others
            return False
        
        return backtrack_search([0]*k, 0)

        
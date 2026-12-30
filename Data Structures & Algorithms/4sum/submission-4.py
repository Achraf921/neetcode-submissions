class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        cnt = Counter(nums)
        nums = sorted(v for v, c in cnt.items() for _ in range(min(c, 4)))
        exists = {num:[] for num in nums}
        for i, num in enumerate(nums):
            exists[num].append(i)
        sol = set()
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                for k in range(j+1, len(nums)):
                    t = target - (nums[i]+nums[j]+nums[k])
                    if t in exists:
                        idx = exists[t][-1] # since i<j<k we need something at the very right end
                        if idx != i and idx!=j and idx !=k and idx>k: # distinctness
                            tup = (nums[i],nums[j],nums[k],t)
                            sol.add(tup) # to keep only unique tuples
        
        true_sol = []
        for i,j,k,w in sol:
            true_sol.append([i,j,k,w])
        return true_sol
        
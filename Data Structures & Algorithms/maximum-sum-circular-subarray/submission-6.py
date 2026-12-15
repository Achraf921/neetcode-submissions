class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        global_max = float('-inf')
        global_min = float('+inf')
        tot = sum(nums)
        sum_min = float('+inf')
        sum_max = float('-inf')
        for num in nums:
            # max 
            if 0>sum_max: sum_max = num
            else: sum_max+=num
            if sum_max>global_max: global_max=sum_max
            #min
            if 0<sum_min: sum_min = num
            else: sum_min+=num
            if sum_min<global_min: global_min=sum_min
        
        return max(global_max, (tot-global_min)) if (tot-global_min)!=0 else global_max 
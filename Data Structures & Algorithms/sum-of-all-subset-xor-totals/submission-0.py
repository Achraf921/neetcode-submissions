class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        # we first need to build the power-set :
        
        power_set = []
        def power_set_build(i):
            if i==len(nums): return
            nonlocal power_set
            my_set = [[nums[i]]]
            if power_set:
                for s in power_set:
                    my_set.append(s.copy() + [nums[i]] )
            power_set = power_set + my_set
            power_set_build(i+1)
        
        power_set_build(0)
        res = 0
        for s in power_set:
            acc=0
            for num in s:
                acc = acc ^ num
            res+=acc
        return res






        
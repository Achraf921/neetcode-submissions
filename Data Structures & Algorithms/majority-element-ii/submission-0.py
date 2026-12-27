class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        counts = {}
        for num in nums:
            if num in counts: counts[num]+=1
            else: counts[num] = 1
        res = []
        for key in counts.keys():
            if counts[key]>len(nums)//3: res.append(key)
        
        return res
        
        
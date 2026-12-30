class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # if elements are not unique, since the array is sorted, they must sit one next to another
        unique = len(nums)
        i=0
        while i+1<len(nums):
            if nums[i]!=nums[i+1]:
                i+=1
            else: # if they are equal
                unique-=1
                tag = nums[i]
                i+=1
                while i<len(nums):
                    if nums[i]==tag: # skipping all other instances
                    # there is no way to not remove in O(n^2)
                        nums.pop(i)
                    else: break
        return unique
        
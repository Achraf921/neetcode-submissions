class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        #let's first count
        count = 0
        for num in nums:
            if num==val: count+=1
        # now we just need to sort of book the right most k elements for the swaps, and iterate and
        # swap
        # 1,2,3,4,5,6
        book = len(nums)-count
        book_start = book
        if count == 0: return len(nums)-count
        for i in range(len(nums)):
            if nums[i]==val:
                if i<book_start:
                    while nums[book]==val: book+=1
                    carry = nums[book]
                    nums[book] = nums[i]
                    nums[i] = carry
                    book+=1

        return len(nums)-count

        
class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        q = deque(reversed(nums))
        for _ in range(k):
            temp = q.popleft()
            q.append(temp)
        for i, num in enumerate(reversed(q)):
            nums[i] = num
        
        

        



            



        
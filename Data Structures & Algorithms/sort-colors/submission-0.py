class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        def merge_sort(l,r):
            if l==r: return
            mid = (l+r)//2
            merge_sort(l,mid)
            merge_sort(mid+1,r)
            il, ir = l, mid+1 # 1, 2 | 4, 3
            buffer = []
            while il<=mid or ir<=r:
                if il<=mid and ir<=r:
                    if nums[il]<=nums[ir]:
                        buffer.append(nums[il])
                        il+=1
                    else: 
                        buffer.append(nums[ir])
                        ir+=1
                elif il<=mid:
                    buffer.append(nums[il])
                    il+=1
                else:
                    buffer.append(nums[ir])
                    ir+=1
            for i in range(l,r+1):
                nums[i] = buffer[i-l]
            
        merge_sort(0,len(nums)-1)



        
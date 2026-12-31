class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        
    # log base 2 of 10 000 is around 13 which is plenty to work with on two
    # binary searches
    # issue being we need to identify i, once we have i, we can run two binary
    # searches 
    # perhaps we could run something binary search like for i
    # we may want to memoize our calls to save on calls

        memo = {}
        def wrapper(num):
            if num in memo: return memo[num]
            res = mountainArr.get(num)
            memo[num]=res
            return res
        # let's search for i
        n = mountainArr.length()
        l,r =0,n-1
        i = -1
        while l<=r:
            mid = (l+r)//2
            if wrapper(mid-1)<wrapper(mid) and wrapper(mid+1)<wrapper(mid):
                i=mid
                break
            elif wrapper(mid-1)>wrapper(mid): # right hand
                l,r=l,mid-1
            else: #lefthand
                l,r=mid+1,r
    
        # now that we have i, we just run two binary searches on both ends of it
        # since the relationship is strict we should be good
        if wrapper(i)==target: return i
        # left side
        l,r = 0, i-1
        left_res=-1
        while l<=r:
            mid = (l+r)//2
            if wrapper(mid)==target:
                left_res=mid
                break
            elif wrapper(mid)>target: l,r=l,mid-1
            else: l,r = mid+1,r
    
        # right side
        l,r = i+1, n-1
        right_res=-1
        while l<=r:
            mid = (l+r)//2
            if wrapper(mid)==target:
                right_res=mid
                break
            elif wrapper(mid)>target: l,r=mid+1,r
            else: l,r = l, mid-1
        if left_res==-1: return right_res
        if right_res==-1: return left_res
        return min(left_res,right_res)







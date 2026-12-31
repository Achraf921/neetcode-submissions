class Solution:
    def mySqrt(self, x: int) -> int:
        # we want n such that :
        #n*n<x and (n+1)*(n+1)>x
        # inital range being [1,x] we want 
        l,r=1,x
        if x==0: return 0
        while l<=r:
            mid = (l+r)//2
            if l*l<x and r*r>x and r-l<=1: return l
            elif l*l==x: return l
            elif r*r==x: return r
            elif mid*mid<x: l,r=mid,r
            else: l,r=l,mid
        return l

        
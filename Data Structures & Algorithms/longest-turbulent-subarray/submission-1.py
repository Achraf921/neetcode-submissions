class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        l,r,max_len,i = 0,0,0,0
        # perhaps we can just try both formats

        # format 1
        if len(arr)==1: return 1
        while i<len(arr)-1:
            l=i
            while i<len(arr)-1:
                if (i%2==0 and arr[i+1]>arr[i]) or (i%2==1 and arr[i+1]<arr[i]):
                    i+=1
                    r=i
                else: break
            max_len = max(max_len,(r-l)+1)
            i+=1
            r=i
        
        l,r=0,0
        #format 2
        i=0
        while i<len(arr)-1:
            l=i
            while i<len(arr)-1:
                if (i%2==0 and arr[i+1]<arr[i]) or (i%2==1 and arr[i+1]>arr[i]):
                    i+=1
                    r=i
                else: break
            max_len = max(max_len,(r-l)+1)
            i+=1
            r=i
        
        return max_len
    

        
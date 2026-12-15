class Solution:
    def minFlipsMonoIncr(self, s: str) -> int:
        # here memoization Stack overflows, we hence need to bottom-up tabulate
        k_0=0
        k_1=0
        for c in reversed(s):
            if c == '0':
                k_0+=1
                k_1= min((1+k_0), k_1)
            elif c=='1':
                k_0=k_0
                k_1 = min((1+k_1),k_0)
        
        return k_1
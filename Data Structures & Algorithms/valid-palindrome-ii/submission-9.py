class Solution:
    def validPalindrome(self, s: str) -> bool:



        def pali(s, saves):
            i=0
            while i < len(s)//2:
                symetric = len(s)-1-i
                if s[symetric]!=s[i]:
                    if saves==1:
                        return pali(s[:symetric]+s[symetric+1:], 0) or pali(s[:i]+s[i+1:], 0)
                    else: return False
                i+=1
            return True

        return pali(s,1)
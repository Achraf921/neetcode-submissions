class Solution:
    def decodeString(self, s: str) -> str:
    
        def rec_parser(l,r):
            if l>r or r>=len(s): return ''
            if s[l].isdigit():
                digits = []
                i=l
                while s[i].isdigit():
                    digits.append(int(s[i]))
                    i+=1
                sumn = 0
                for k, num in enumerate(list(reversed(digits))):
                    sumn+=num*10**(k)
                # then we just need to find the brackets using a rhs pointer
                # as left is already solved
                left_brack = i
                right_brack = i+1
                counter = 1
                while True: 
                    if s[right_brack]=='[': counter+=1
                    elif s[right_brack]==']':counter-=1
                    if counter==0: break
                    right_brack+=1
                strres = rec_parser(left_brack+1, right_brack-1)
                res = ''
                for _ in range(sumn):
                    res+=strres
                res+=rec_parser(right_brack+1,r)
                return res
            else: # not a digit:
                return s[l]+ rec_parser(l+1,r)
            
        return rec_parser(0,len(s)-1)
                    

                

                

        
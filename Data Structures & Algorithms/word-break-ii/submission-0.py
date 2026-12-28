class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:

        acc = []
        dct = {word for word in wordDict}

        def wordbreak(acc, l, i):
            if i>len(s):
                if l==len(s): return acc
                else: return []
            if s[l:i+1] in dct:
                s2 = s[l:i+1]
                newacc = acc.copy()
                for k in range(len(acc)):
                    newacc[k]+=" "+s2
                return (wordbreak(newacc,i+1,i+1) + wordbreak(acc,l,i+1))
                #       take,                       skip
            else:
                return wordbreak(acc,l,i+1)
            

        print(wordbreak([],0,0))
        res = [s.strip() for s in wordbreak([""],0,0) ]
        return res

                
                

            # isracecarcar
            # is race car car
            # is racecar car
            #



            
        
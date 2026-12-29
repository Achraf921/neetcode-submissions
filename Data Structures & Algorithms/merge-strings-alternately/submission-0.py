class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        pt1, pt2 = 0,0
        sol=''
        i=0
        while pt1 < len(word1) or pt2 < len(word2):
            if pt1<len(word1) and pt2>=len(word2): 
                sol+=word1[pt1]
                pt1+=1
            elif pt2<len(word2) and pt1>=len(word1): 
                sol+=word2[pt2]
                pt2+=1
            elif pt1<len(word1) and pt2<len(word2) and i%2==0:
                sol+=word1[pt1]
                pt1+=1
            elif pt2<len(word2) and pt1<len(word1) and i%2==1:
                sol+=word2[pt2]
                pt2+=1
            i+=1

        return sol
        
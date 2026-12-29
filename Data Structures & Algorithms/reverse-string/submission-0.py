class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        for i in range(len(s)//2):
            symetric = len(s)-1-i
            hold = s[symetric]
            s[symetric] = s[i]
            s[i] = hold
        
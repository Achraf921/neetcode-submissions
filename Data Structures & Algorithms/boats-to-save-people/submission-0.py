class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        # [1,5,10,6], limit = 11
        # greedy: 10+1, 6+5, 1
        # DP: 7+5,

        # greedy kinda seems to work
        # min number of boats is n//2
        people.sort()
        r = len(people)-1
        l=0
        boats= 0
        if l==r: return 1

        while l<=r:
            if people[l]+people[r]<=limit:
                l+=1
                r-=1
                boats+=1
            else: # right has to be on it's own, we'll try left with a smaller one
                r-=1
                boats+=1
        return boats

        
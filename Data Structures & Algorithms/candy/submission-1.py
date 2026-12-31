class Solution:
    def candy(self, ratings: List[int]) -> int:
        # well we could first build an elevation map in one way and then starting from
        # there in the other and see wassup
        n = len(ratings)
        elevation = [1]*n # each child has at least one candy
        for i in range(1,len(ratings)):
            if ratings[i-1]<ratings[i]:
                elevation[i]=elevation[i-1]+1 # minimum increase
            else:
                elevation[i]=1 # inferior or equal to its left neighboor
            # on inferior or equal we don't do shit
        
        # now we walk the other way around
        # 1,3,2
        # 1,2,2
        for i in range(n-2,-1,-1): # we must hence de-elevate when needed
            # we must enumerate the scenarios
            if ratings[i]>ratings[i+1]:
                if elevation[i]<=elevation[i+1]: elevation[i]=elevation[i+1]+1
        
        return sum(elevation)





        
            



        
        
        
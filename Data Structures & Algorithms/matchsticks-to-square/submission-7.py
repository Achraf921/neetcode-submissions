class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        # so we pretty much need to partition the array in 4 equal 
        # sub-sequences
        # well it needs to exactly sum to 1/4 th
        # we need it done 3 times, reducing the set of available numbers by the ones we've
        # picked every time
        
        arr_sum = sum(matchsticks)
        if arr_sum % 4 != 0: return False
        target = arr_sum // 4
        
        # here we split the state along the three, we hence have about 7 cases
        # and we can't really memoize or it would make it 4D DP which I am not sure
        # would be efficient
        # we also need to prune very hard, this is all we got

        matchsticks.sort(reverse=True) # apparently, reversing will try the larger sticks first
        # which are more likely to fail

        def backtrack_search(i, res):
            if res[0]==target and res[1]==target and res[2]==target and res[3]==target: return True
            if res[0]>target or res[1]>target or res[2]>target or res[3]>target: return False
            
            if i>=len(matchsticks): return False
            if res[0]<target and res[0]+matchsticks[i]<=target:
                take1 = backtrack_search(i+1,(res[0]+matchsticks[i],res[1],res[2],res[3]))
            else: take1 = None
            if res[1]<target and res[1]+matchsticks[i]<=target:
                take2 = backtrack_search(i+1,(res[0],res[1]+matchsticks[i],res[2],res[3]))
            else: take2 = None
            if res[2]<target and res[2]+matchsticks[i]<=target:
                take3 = backtrack_search(i+1,(res[0],res[1],res[2]+matchsticks[i],res[3]))
            else: take3 = None
            if res[3]<target and res[3]+matchsticks[i]<=target:
                take4 = backtrack_search(i+1,(res[0],res[1],res[2],res[3]+matchsticks[i]))
            else: take4 = None

            result = False
            if take1: result = result or take1
            if take2: result = result or take2
            if take3: result = result or take3
            if take4: result = result or take4

            return result
        
        return backtrack_search(0, (0,0,0,0))
            




        
        
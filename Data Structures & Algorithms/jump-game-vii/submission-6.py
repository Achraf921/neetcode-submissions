class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        # ok so here, we greedily try, from maxJump to minJump to land
        # a zero at each step, here greedy may not work, counterexample
        # well nvm, greedy seems to work as my counter example was impossible
        # let's try it

        # actually here, greedy doesn't work
        st = [c for c in s] # since strings are immutable
        st[0]='7'
        pos,count=0,0
        while pos<len(st):
            # entering is pos-min and exiting is pos-max-1
            if pos-maxJump-1>=0 and st[pos-maxJump-1]=='7':
                count-=1
            if pos-minJump>=0 and st[pos-minJump]=='7':
                count+=1

            if pos==len(st)-1: return count>0 and st[pos]=='0'
            if count>0 and st[pos]=='0': st[pos]='7'# reachable
            pos+=1

        
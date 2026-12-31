class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        # perhaps here, the optimal strategy may be just for one another 
        # to greedily take their rights awy until at least one is remaining
        # let's first set counts

        radiant, dire = 0,0
        # should work in O(n)
        for c in senate:
            if c=='R': radiant+=1
            elif c=='D': dire+=1
        
        # since they vote from right to left we should be able to iterate
        mask = [True]*len(senate)


        Rblocks,Dblocks=0,0 # those survive rounds
        while radiant>0 and dire>0:
            for i in range(len(senate)):
                if radiant ==0: return 'Dire'
                elif dire==0: return 'Radiant'
                if mask[i]==True:
                    if senate[i]=='R':
                        if Rblocks>0:
                            mask[i]=False
                            radiant-=1
                            Rblocks-=1
                        else:
                            Dblocks+=1 # stacks up a block for next turn
                    elif senate[i]=='D':
                        if Dblocks>0:
                            mask[i]=False
                            dire-=1
                            Dblocks-=1
                        else:
                            Rblocks+=1
                else: continue

        if radiant ==0: return 'Dire'
        elif dire==0: return 'Radiant'
                

        
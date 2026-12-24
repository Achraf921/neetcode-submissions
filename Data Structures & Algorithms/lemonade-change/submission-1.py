class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        # when a customer passes a 5$ dollar bill, we don't keep any change 
        # whsen a customer passes 10$, we need a 5$ in bank
        # when a customer passes a 20, we either pass a 10 and 5 
        # or 3 5s, goal is likely to keep 5s for 10s as 10s can only be served
        # for 20s, hence strategy will be to greedily use 10s to serve 20s
        # 5, 10
        bank = [0]*2 # the 20s, count is useless as it can never serve as 
        # change
        for bill in bills:
            if bill==5:
                bank[0]+=1
                continue
            if bill==10:
                bank[1]+=1
                if bank[0]==0:
                    return False
                else: bank[0]-=1
            elif bill==20: # we prioritize 10s when possible, last resort to 5s
                if bank[1] !=0 and bank[0] !=0:
                    bank[1]-=1
                    bank[0]-=1
                elif bank[0]>=3:
                    bank[0]-=3
                else: return False
        
        return True
        
        
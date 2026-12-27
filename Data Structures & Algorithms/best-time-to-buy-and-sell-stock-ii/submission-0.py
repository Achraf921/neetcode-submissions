class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # here we kinda chain trades together, and since the delta will always realize though
        # one big trade or many small ones, we must un-see this as a decision making problem 
        # almost like a gradient flow problem
        acc = 0
        for i in range(0,len(prices)-1):
            res = prices[i+1]-prices[i]
            if res>0: acc+=res
        return acc
        
        

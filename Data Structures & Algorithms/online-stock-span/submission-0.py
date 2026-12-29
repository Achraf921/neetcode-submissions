class StockSpanner:

    def __init__(self):
        # we want a monotonically decreasing stack
        self.s = []
        self.day = 0
        

    def next(self, price: int) -> int:
        if not self.s:
            self.s.append([self.day,price])
            self.day+=1
            return self.day
        else:
            if price<self.s[-1][1]:
                self.s.append([self.day, price])
                self.day+=1
                return 1
            else: # equal or inferior
                prev = self.day
                while self.s and price>=self.s[-1][1]:
                    prev = self.s[-1][0]
                    self.s.pop()
                diff = self.day-prev+1
                self.s.append([prev,price])
                self.day+=1
                return diff
                

        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)
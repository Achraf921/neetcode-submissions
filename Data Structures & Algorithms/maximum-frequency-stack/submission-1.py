class FreqStack:

    def __init__(self):
        # apparently we should use an array of heaps 
        # and a dict num->freq
        # and perhaps use the freqs dict as a way to tell expired from 
        # true appart
        # using multiple stacks keep the history, and actually
        # those values are never stale, as it keeps frequency history
        self.stacks = []
        self.freqs = {}

    def push(self, val: int) -> None:
        if val not in self.freqs:
            self.freqs[val]=1
        else: self.freqs[val]+=1
        if len(self.stacks)<self.freqs[val]:
            self.stacks.append([val])
        else:
            self.stacks[self.freqs[val]-1].append(val)
        

    def pop(self) -> int:
        while len(self.stacks[-1])==0:
            self.stacks.pop()
        best = self.stacks[-1].pop()
        self.freqs[best]-=1
        return best
        


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()
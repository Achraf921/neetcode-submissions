class MyHashMap:
    class ListNode():
        def __init__(self, val, nxt=None):
            self.val = val
            self.nxt = None

    def __init__(self):
        self.buckets = [None]*10
        self.m = 10
        self.n = 0
        

    def put(self, key: int, value: int) -> None:
        if self.get(key)!=-1:
            # we update without incrementing anything
            cur = self.buckets[key%self.m]
            if cur.val[0]==key:
                cur.val=(key,value)
                return
            while cur and cur.val[0]!=key:
                cur = cur.nxt
            cur.val = (key,value) # this is safe since existence is guaranteed
            return
        if self.n/self.m>0.75: # double
            self.m*=2
            self.buckets = self.buckets + [None]*(self.m//2)
            for i in range(self.m//2):
                cur = self.buckets[i]
                if cur:
                    pairs = []
                    while cur.nxt:
                        pairs.append(cur.val)
                        cur = cur.nxt
                    pairs.append(cur.val)
                    for k,v in pairs: self.put(k,v)

        insert = key%self.m
        cur = self.buckets[insert]
        if not cur:
            self.buckets[insert] = self.ListNode(val=(key,value))
            self.n+=1
            return
        else:
            while cur.nxt:
                if cur.val == (key,value): return # already exists
                cur = cur.nxt
            cur.nxt = self.ListNode(val=(key,value))
            self.n+=1
            return



        

    def get(self, key: int) -> int:
        cur = self.buckets[key%self.m]
        if not cur: return -1
        if cur.val[0] == key: return cur.val[1]
        if not cur.nxt: return -1
        while cur.nxt is not None:
            if cur.nxt.val[0] == key: return cur.nxt.val[1]
            cur = cur.nxt
        return -1
        

    def remove(self, key: int) -> None:
        trial = self.get(key)
        if trial==-1: return # doesn't exitst, otherwise we can assume it exists
        cur = self.buckets[key%self.m]
        if cur.val[0]==key:
            self.buckets[key%self.m] = cur.nxt
            return
        while cur.nxt.val[0] != key: # no need for guardrail, existance is guaranteed
            cur = cur.nxt
        store = cur.nxt
        cur.nxt = cur.nxt.nxt
        store.next = None
        return

        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)
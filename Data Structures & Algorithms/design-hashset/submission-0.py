class MyHashSet:

    class ListNode():
        def __init__(self, num, nxt=None):
            self.num = num
            self.nxt = None

    def __init__(self):
        self.slots = [None]*10
        self.n = 0 
        self.m = 10 # we'll use this to keep the loading rate below 0.76, 
        # we'll use modulo as hash function

        

    def add(self, key: int) -> None:
        if self.contains(key): return
        if ((self.n)+1)/self.m > 0.75: # we need to clear back below 0.75
            self.slots = self.slots + [None]*self.m
            self.m+=self.m
            self.n+=1
            insert = key%self.m
            for i in range(self.m//2):
                node = self.slots[i]
                nums = []
                while node:
                    node.append(node.num)
                    node = node.nxt
                for num in nums:
                    self.add(num) #re inserting every number

            if self.slots[insert] is None:
                self.slots[insert] = self.ListNode(num=key)
            else:
                cur = self.solts[insert]
                while cur.nxt is not None: cur = cur.nxt #init the linked list
                cur.nxt = self.ListNode(num=key) # chain
        else:
            insert = key%self.m
            cur = self.slots[insert]
            if not cur:
                self.slots[insert] = self.ListNode(num=key)
            else:
                while cur.nxt is not None: cur = cur.nxt
                cur.nxt = self.ListNode(num=key)

    def remove(self, key: int) -> None:
        insert = key%self.m
        if self.slots[insert] is None: return
        cur = self.slots[insert]
        if cur.num == key:
            if not cur.nxt: 
                self.slots[insert] = None
                return
            if not cur.nxt.nxt:
                store = cur
                self.slots[insert] = cur.nxt
                store.nxt = None
                return
            par = None
            while cur.nxt is not None:
                cur.num = cur.nxt.num  # we slide
                par = cur
                cur = cur.nxt
            par.nxt = None
            self.n-=1
        else:
            while cur.nxt and cur.nxt.num != key:
                cur = cur.nxt
            if cur.nxt is None: return # doesn't exist
            store = cur.nxt
            cur.nxt = cur.nxt.nxt
            store.nxt = None # un-linking
            self.n-=1
        

    def contains(self, key: int) -> bool:
        insert = key%self.m
        if not self.slots[insert]: return False
        cur = self.slots[insert]
        if cur.num == key: return True
        while cur.nxt and cur.nxt.num != key: cur = cur.nxt
        if not cur.nxt: return False
        return True
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)
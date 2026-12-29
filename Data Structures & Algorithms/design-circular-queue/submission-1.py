class MyCircularQueue:
    class ListNode():
        def __init__(self, item, next=None):
            self.next = next
            self.item = item

    def __init__(self, k: int):
        self.capacity = k
        self.flow = 0
        self.head = None
        self.tail = None

        

    def enQueue(self, value: int) -> bool:
        if self.flow==self.capacity: return False
        node = self.ListNode(item=value)
        if not self.tail and not self.head: # only scenario where we don't have a tail
            self.tail = node
            self.head = node
        else:
            self.tail.next = node
            self.tail = node
        self.flow+=1
        return True
        

    def deQueue(self) -> bool:
        if not self.head: return False
        newhead = self.head.next
        retval = self.head.item
        self.head.next = None
        self.head = newhead
        self.flow-=1
        if self.flow==0: # we must also remove the tail
            self.tail = None
        return True
        

    def Front(self) -> int:
        if self.flow==0: return -1
        return self.head.item
        

    def Rear(self) -> int:
        if self.flow==0: return -1
        return self.tail.item
        

    def isEmpty(self) -> bool:
        return self.flow==0
        

    def isFull(self) -> bool:
        return self.flow==self.capacity
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()
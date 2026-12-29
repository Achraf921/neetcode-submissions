# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:

        def reversell(head, l,r,ct):
            if ct<l:
                head.next = reversell(head.next, l,r, ct+1)
                return head
            elif ct>right:
                return head
            else: # we reverse the portion
                cur = head
                target = head.next
                oldhead=head
                while ct+1<=right:
                    store = target.next
                    target.next=cur
                    cur = target
                    target = store  
                    ct+=1    
                oldhead.next = target
                return cur

        return reversell(head, left, right, 1)
            
        
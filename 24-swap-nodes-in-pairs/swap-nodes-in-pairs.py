# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        d=ListNode(0)
        d.next=head
        t=d
        while t.next and t.next.next:
            nxt=t.next
            nnt=nxt.next
            nxt.next=nnt.next
            nnt.next=nxt
            t.next=nnt
            t=nxt
        return d.next
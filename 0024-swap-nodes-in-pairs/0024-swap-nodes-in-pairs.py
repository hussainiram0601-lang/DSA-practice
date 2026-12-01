# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0 , head)
        prev , curr = dummy , head

        while curr and curr.next:
            nxtPair = curr.next.next
            second = curr.next

            curr.next = nxtPair
            second.next = curr
            prev.next = second

            prev = curr
            curr = nxtPair
        
        return dummy.next
        
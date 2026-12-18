# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        left , right = ListNode() , ListNode()
        right_tail, left_tail = right , left
        while head :
            if head.val < x:
                left_tail.next = head
                head = head.next
                left_tail = left_tail.next
            else:
                right_tail.next = head
                head = head.next
                right_tail = right_tail.next
        left_tail.next , right_tail.next = right.next , None
        

        return left.next
        
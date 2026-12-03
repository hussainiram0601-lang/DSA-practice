# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        dummy = ListNode(0 , head)
        prevg = dummy

        while True:
            kth = self.helper(prevg , k)
            if not kth:
                break
            nextg = kth.next 
            prev , curr = kth.next , prevg.next
            while curr != nextg:

                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp
            tmp = prevg.next
            prevg.next = kth
            prevg = tmp
        return dummy.next



    def helper(self , curr , k):
        while curr and k >0:
            curr = curr.next
            k-=1
        return curr
        
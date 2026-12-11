# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def removeElements(self, head, val):
        dummy = ListNode(0, head)
        curr = dummy
        
        while curr.next:
            if curr.next.val == val:
                # Bypass the matching node
                curr.next = curr.next.next
            else:
                # Only advance when the next node is kept
                curr = curr.next
                
        return dummy.next

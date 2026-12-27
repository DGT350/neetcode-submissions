# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev,curr = None, head

        while curr:
            #temperary linknoe
            temp = curr.next
            # Reverse the current node's pointer
            curr.next = prev
            # Move prev to the current node
            prev = curr 
            # Move curr to the original next node
            curr = temp 

        return prev

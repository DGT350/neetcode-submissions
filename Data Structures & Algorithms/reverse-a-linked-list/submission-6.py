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
            #set the node equal to previous 
            curr.next = prev
            #move prev to curr 
            prev = curr 
            curr = temp 

        return prev

"""# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

Given the head of a singly linked list, reverse the list, and return the reversed list.

Input: head = [1,2,3,4,5]
Output: [5,4,3,2,1]

The number of nodes in the list is the range [0, 5000].
-5000 <= Node.val <= 5000

brute force: iterate through the list and build a new list, put every single node at the front of the new list, so at the end of the iteration, the new list will be reversed. O(n) TC and O(n) SC.

We can optimize the O(n) SC to O(1) with 3 pointers. A prev, curr, and a temp node. """

class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:    # type: ignore
        prev = None
        curr = head
        
        while curr is not None:
            temp = curr.next
            curr.next = prev
            prev = curr 
            curr = temp
        
        return prev 

            
        
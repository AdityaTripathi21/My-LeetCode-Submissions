"""# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

Given the head of a singly linked list, return the middle node of the linked list.

If there are two middle nodes, return the second middle node.

The number of nodes in the list is in the range [1, 100].
1 <= Node.val <= 100

brute force: use a counter and iterate through the list, at the end the counter will have the len of the list, do a 2nd pass with another counter and when this counter is equal to half the previous counter, return that node. O(n) TC because you iterate through the entire list and then half of it again. The 2 counters are both O(1) SC. 

This brute force approach is asymptotically optimal because the slow/fast pointer approch is still 
O(n) TC and O(1) SC. However you only need one pass for that approach, but the TC is still O(n). """

class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None: # type: ignore
        slow = head
        fast = head

        while fast is not None and fast.next is not None:
            fast = fast.next.next
            slow = slow.next    # type: ignore
        
        return slow 
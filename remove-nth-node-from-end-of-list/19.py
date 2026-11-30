"""# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


Given the head of a linked list, remove the nth node from the end of the list and return its head.
Input: head = [1,2,3,4,5], n = 2
Output: [1,2,3,5]

The number of nodes in the list is sz.
1 <= sz <= 30
0 <= Node.val <= 100
1 <= n <= sz

brute force: simple two pass approach, for the first pass, we can use a counter and figure out where the node we need to remove is. For the second pass, we remove that node. So that's O(n) TC and O(1) SC. 

Since we need to return the head always, we should use a dummy node to keep track of it. Also, there'll be a case where we remove the head, so keep track of that.

We can use 2 pointers for this, where we have one fast and slow pointer, but they both move at the same pace, and the only difference is that fast is ahead of slow by n. So in that example, when fast is at the end of the list, slow should be at 3, so then the node to remove is slow.next. So the distance between them should be n + 1. The way to go about this is using the dummy node, so we start slow at the dummy node, and we start fast at the head. We increment fast by n, so then in the example fast ends up at 3, while slow is still at dummy. So then you keep incrementing, so then fast is 4, slow is 1, and then fast is 5, slow is 2, and then fast is out of bounds and slow is 3. So then we simply remove slow.next, and then we return dummy.next. The dummy node also lets us handle the head edge case where we need to remove it, and we can still do dummy.next. """

class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:   # type: ignore
        dummy = ListNode()  # type: ignore
        dummy.next = head
        slow = dummy
        fast = head

        while n != 0:
            fast = fast.next    # type: ignore
            n -= 1
        
        while fast is not None:
            fast = fast.next
            slow = slow.next
        
        slow.next = slow.next.next
        return dummy.next
        
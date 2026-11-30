"""# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


You are given the head of a singly linked-list. The list can be represented as:

L0 → L1 → … → Ln - 1 → Ln
Reorder the list to be on the following form:

L0 → Ln → L1 → Ln - 1 → L2 → Ln - 2 → …
You may not modify the values in the list's nodes. Only nodes themselves may be changed.

Input: head = [1,2,3,4]
Output: [1,4,2,3]

brute force: store the references of all the nodes in an array, and start from the first index and the last index and keep moving inwards, O(n) TC and O(n) SC. 

We can use fast and slow pointers to find the middle, and once we find the middle, we can split the list in half, so 1,2,3,4 becomes 1,2 and 3,4. Afterwards, we reverse the 2nd half, so it becomes 4,3. Now, we take pointers starting at the head of both of these lists and just combine them. """


class Solution:
    def reorderList(self, head: ListNode | None) -> None:   # type: ignore
        """
        Do not return anything, modify head in-place instead.
        """
        slow = head
        fast = head.next  # type: ignore

        while fast is not None and fast.next is not None:
            fast = fast.next.next
            slow = slow.next  # type: ignore
        
        second = slow.next  # type: ignore
        slow.next = None  # type: ignore

        prev = None
        
        while second:
            tmp = second.next
            second.next = prev
            prev = second
            second = tmp
        
        second = prev
        first = head
        
        while second:
            tmp_1, tmp_2 = first.next, second.next  # type: ignore
            first.next = second  # type: ignore
            second.next = tmp_1
            first = tmp_1
            second = tmp_2
        

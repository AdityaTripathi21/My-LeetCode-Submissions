"""# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

You are given the heads of two sorted linked lists list1 and list2.

Merge the two lists into one sorted list. The merged list must contain all the original nodes, with their links rearranged so that the values are in non-decreasing order.

Return the head of the merged linked list.

The number of nodes in both lists is in the range [0, 50].
-100 <= Node.val <= 100
Both list1 and list2 are sorted in non-decreasing order.

brute force: both lists are sorted. Traverse both lists and find the minimum each time between the two lists and add that. Let m = len(list1) and n = len(list2), you can't get more efficient than O(n + m) because you have to traverse both lists in full. The brute force approach is the efficient and optimal approach.

In this example: you start with pointers at both heads, compare them, add the minimum, in this case there's a tie, so just take from the first one, move the first pointer to the second node so now it's at 2, the 2nd pointer is still at 1, compare 1 and 2, add 1 move the 2nd pointer to 3, compare 2 and 3, add 2 move the 1st pointer to 4, compare 3 and 4, move the 2nd pointer to 4, compare 4 and 4, tie so add the 1st pointer, move it along, it's at None now, if any of the pointers are at None, just add the rest of the other list. """

class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None: # type: ignore
        o = list1
        t = list2

        dummy = ListNode()  # type: ignore
        tail = dummy   

        while o is not None and t is not None:
            o_val = o.val
            t_val = t.val

            if o_val <= t_val:
                tail.next = o
                o = o.next
            else:
                tail.next = t
                t = t.next
            
            tail = tail.next
        
        if o is None:
            while t is not None:
                tail.next = t
                t = t.next
                tail = tail.next 
        else:
            while o is not None:
                tail.next = o
                o = o.next
                tail = tail.next 
        
        return dummy.next
        


                
        
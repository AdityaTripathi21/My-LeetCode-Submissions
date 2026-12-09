"""# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


The number of nodes in each linked list is in the range [1, 100].
0 <= Node.val <= 9
It is guaranteed that the list represents a number that does not have leading zeros.

need to have a carry, when l1.val + l2.val >= 10, carry = 1, carry it over to next element, and then reset carry if the sum is less than 10.

adding two lists with the same length is pretty straightforward, however they can differ in length
it is guaranteed that both lists aren't empty, however as you iterate, one could empty out before the other. ex: Input: l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9] Output: [8,9,9,9,0,0,0,1]

you have pointers to both lists, and you keep going while both of these pointers aren't None. Once this condition is no longer met, then you have 2 cases, one where l1 is empty and one where l2 is empty. Also have to keep track of carry still. Also have to build a new list"""

class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None: # type: ignore
        one = l1
        two = l2
        sum_node = ListNode()  # type: ignore
        dummy = sum_node
        carry = 0


        while one and two:
            digit_sum = one.val + two.val + carry
            if digit_sum >= 10:
                carry = 1
                digit_sum = digit_sum - 10
            else:
                carry = 0
            new_node = ListNode(digit_sum)  # type: ignore
            sum_node.next = new_node
            sum_node = new_node
            one = one.next
            two = two.next
        
        while one:
            digit_sum = one.val + carry
            if digit_sum >= 10:
                carry = 1
                digit_sum = digit_sum - 10
            else:
                carry = 0
            new_node = ListNode(digit_sum)  # type: ignore
            sum_node.next = new_node
            sum_node = new_node
            one = one.next
        
        while two:
            digit_sum = two.val + carry
            if digit_sum >= 10:
                carry = 1
                digit_sum = digit_sum - 10
            else:
                carry = 0
            new_node = ListNode(digit_sum)  # type: ignore
            sum_node.next = new_node
            sum_node = new_node
            two = two.next
        
        if carry:
            new_node = ListNode(1)  # type: ignore
            sum_node.next = new_node
            sum_node = new_node
        
        return dummy.next

        

            
        
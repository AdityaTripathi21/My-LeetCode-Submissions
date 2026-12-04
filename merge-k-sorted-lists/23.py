"""# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


You are given an array of k linked-lists lists, each linked-list is sorted in ascending order.

Merge all the linked-lists into one sorted linked-list and return it.

Input: lists = [[1,4,5],[1,3,4],[2,6]]
Output: [1,1,2,3,4,4,5,6]
Explanation: The linked-lists are:
[
  1->4->5,
  1->3->4,
  2->6
]
merging them into one sorted linked list:
1->1->2->3->4->4->5->6

k == lists.length
0 <= k <= 10^4
0 <= lists[i].length <= 500
-104 <= lists[i][j] <= 10^4
lists[i] is sorted in ascending order.
The sum of lists[i].length will not exceed 10^4.

Brute force: Start with a pointer at the head of all k lists, find the minimum between these pointers, move that pointer forward, and repeat this step until all the elements across all lists have been consumed. If a list's pointer is None, you skip it. This is a O(nk) TC because there are k lists, and finding the minimum at each step takes k - 1 comparisons, so the scan is O(k), and you're iterating over all n nodes. 

The thing to optimize is finding the minimum each time. Since we're repeatedly taking the minimum at each step, we could use a min heap, and we put all nodes at the current step into a heap, so then finding the minimum is a log(k) operation. 

The heap will always have k elements, so let's say you have 3 elements in the heap, so k = 3, once you pop the minimum, the next element from that minimum's list should be added to the list, and you don't know if it's the minimum between the other k - 1 elements, so add it.

The TC is O(n log k) because every node is processed once and each step is O(log k) because of heap.

Okay ignoring all of this, you heapify the initial heads once and that's O(k), and popping a node off the heap is O(log k) because you remove it, move the last item to the root, and the repair can take at most log k levels. So that's O(k) for heapify, O(log k) for popping, O(log k) for pushing its successor, and O(1) for linking it to the result and moving the pointer to its sucessor. And you do all these steps but heapify across n nodes, so that's O(k + n * (log k + log k + 1)), and since k <= n, that's O(n * log k) for TC, and O(k) for SC since the heap can hold k elements. """

class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None: # type: ignore
        heap = []
        dummy = ListNode(0) # type: ignore
        tail = dummy
        
        for i, head in enumerate(lists):
            if head is not None:
                heap.append((head.val, i, head))    # if two nodes are equal in value, use i tiebreak

        heapq.heapify(heap) # type: ignore

        while heap:
            _, i, node = heapq.heappop(heap) # type: ignore
            successor = node.next

            tail.next = node
            tail = node

            if successor is not None:
                heapq.heappush(heap, (successor.val, i, successor)) # type: ignore
        
        return dummy.next

        



"""Given an integer array nums and an integer k, return the kth largest element in the array.
Note that it is the kth largest element in the sorted order, not the kth distinct element.
Can you solve it without sorting?

1 <= k <= nums.length <= 10^5
-10^4 <= nums[i] <= 10^4

nums = [3,2,1,5,6,4], k = 2

Brute force: sort the array O(n lg n), and return arr[-k], can make it more efficient with heap
If we keep a min heap of size k, the kth largest element can be at the root of the heap, and retrieving is O(1) operation. We'll go over the entire list so that's O(n) and every push is lg k because pushes start at the bottom level and there are lg k levels, and we're potentially pushing n times, so that's O(n + n lg k)"""



import heapq


class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap = []

        for num in nums:
            if len(heap) < k:
                heapq.heappush(heap, num)
            elif num > heap[0]:
                heapq.heapreplace(heap, num)
        
        return heap[0]
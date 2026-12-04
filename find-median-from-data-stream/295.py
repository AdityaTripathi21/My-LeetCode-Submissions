"""The median is the middle value in an ordered integer list. If the size of the list is even, there is no middle value, and the median is the mean of the two middle values.

For example, for arr = [2,3,4], the median is 3.
For example, for arr = [2,3], the median is (2 + 3) / 2 = 2.5.
Implement the MedianFinder class:

MedianFinder() initializes the MedianFinder object.
void addNum(int num) adds the integer num from the data stream to the data structure.
double findMedian() returns the median of all elements so far. Answers within 10-5 of the actual answer will be accepted.

-10^5 <= num <= 10^5
There will be at least one element in the data structure before calling findMedian.
At most 5 * 10^4 calls will be made to addNum and findMedian.

brute force: we can maintain all numbers in a list, and every single time a new number is added, we sort the list, which is O(n lg n) and then we can return the median, however this is extremely inefficient because each call to findMedian would be O(n lg n), and if there are n calls being made, that's O(n^2 lg n). addNum would still be O(1) because we would just append the element and not sort it. A better approach would be to maintain a sorted list which means every single a number is added, we could perform binary search on the array which is O(log n) to figure out where to insert the element, and then we can shift n elements, so that's O(n + log n) = O(n). This would make calls to findMedian O(1) because the list is sorted. The SC is O(n) because we need to maintain a list of n elements.

Is there a way to optimize the TC for both addNum and findMedian? 

The heap approach naturally arises when you consider a list with an even size, considering the list is sorted, the median is calculated from the greatest value from the lower half and the smallest value from the upper half. However, we don't even need to sort the entire list, we only need 2 extreme values to do our calculation, and we can retrieve these values efficiently using heaps. We have a max heap for the lower half, so the greatest value from the lower half is always available, and a min heap for the upper half, so the smallest value from the upper half is always available. This means we can retrieve both values in O(1) time and calculating the median is always an O(1) operation. However, addNum will be a log(n) operation because adding a value to a heap is O(log n). You also need to keep track of where to add the values to and what to do when the heaps get unbalanced. When adding a new value, if the value is less than the root of the min heap, add it to the max heap, otherwise add it to the min heap. We want the heaps to be approximately equal, so they can differ in length by at most 1, otherwise we need to rebalance the heaps."""


import heapq


class MedianFinder:

    def __init__(self):
        self.lower_half = []    # max heap (negate all values)
        self.upper_half = []    # min heap
        

    def addNum(self, num: int) -> None:
        lower = self.lower_half
        upper = self.upper_half

        if not lower or num <= -lower[0]:
            heapq.heappush(lower, -num) 
        else:
            heapq.heappush(upper, num)
        
        if abs(len(lower) - len(upper)) >= 2:
            if len(lower) > len(upper):
                root = heapq.heappop(lower) # negative value
                heapq.heappush(upper, -root)
            else:
                root = heapq.heappop(upper)
                heapq.heappush(lower, -root)    # negative value
        
        

    def findMedian(self) -> float:
        lower = self.lower_half
        upper = self.upper_half

        if len(lower) > len(upper):
            return -lower[0]
        if len(upper) > len(lower):
            return upper[0]

        return (-lower[0] + upper[0]) / 2
        
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()
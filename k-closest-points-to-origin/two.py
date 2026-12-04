"""Given an array of points where points[i] = [xi, yi] represents a point on the X-Y plane and an integer k, return the k closest points to the origin (0, 0).

The distance between two points on the X-Y plane is the Euclidean distance (i.e., √(x1 - x2)2 + (y1 - y2)2).

You may return the answer in any order. The answer is guaranteed to be unique (except for the order that it is in).

Input: points = [[1,3],[-2,2]], k = 1
Output: [[-2,2]]
Explanation:
The distance between (1, 3) and the origin is sqrt(10).
The distance between (-2, 2) and the origin is sqrt(8).
Since sqrt(8) < sqrt(10), (-2, 2) is closer to the origin.
We only want the closest k = 1 points from the origin, so the answer is just [[-2,2]].

1 <= k <= points.length <= 10^4

we want the k closest points to the origin, so we use a max heap. Brute force approach would be to sort all the points in ascending order and return the top k which also uses extra O(k) space for a slice of the list. Sorting is O(n lg n), so TC = O(n lg n)"""

class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        heap = []
        
        for x, y in points:
            dist = sqrt(x ** 2 + y ** 2)    # type: ignore
            entry = (-dist, x, y)
            if len(heap) < k:
                heapq.heappush(heap, entry) # type: ignore
            elif entry[0] > heap[0][0]:
                heapq.heapreplace(heap, entry) # type: ignore
        
        return [[x,y] for _, x, y in heap]
        
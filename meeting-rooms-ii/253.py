"""Given an array of meeting time intervals intervals where intervals[i] = [starti, endi], return the minimum number of conference rooms required.


Input: intervals = [[0,30],[5,10],[15,20]]
Output: 2

1 <= intervals.length <= 10^4
0 <= starti < endi <= 10^6

same thing as meeting rooms II, but instead of figuring out if two intervals overlap, if intervals overlap, you need different meeting rooms. 

Input: intervals = [[0,30],[5,10],[15,20]]
since [0,30] and [5,10] overlap, that means that they need separate meeting rooms. You start off your number of meeting rooms required at 1 because you assume that none of the intervals overlap. If you find an overlap between intervals, just add 1 to the count.

[[9,10],[4,9],[4,17]]
[4, 9] [4,17] [9, 10]

this approach is wrong due to the above testcase. I only check if one room is busy, and this assumes every other room is also busy, however other rooms could've finished up, like [4,9] in this case when I add [9,10]. So, when I'm looking at a meeting time, I need to check what the earliest end time is, so in that case, the start time of 9 is equal to the end time of 9, so I know I can just use this room again, so then I would update the end time of the room to 10. Now if I had an overlap like [4,17] with [4,9], I know I need another room. Since I only need to get the minimum end time, but I still need to keep track of the other end times, I can use a heap which represents every room. At the end, I can return the len of the heap.

"""

class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        intervals.sort(key = lambda i: i[0])
        heap = [intervals[0][1]]

        for i in range(1, len(intervals)):
            start, end = intervals[i]
            if start >= heap[0]:
                heapq.heapreplace(heap, end)    # type: ignore
            else:
                heapq.heappush(heap, end)  # type: ignore
        
        return len(heap)
            
        
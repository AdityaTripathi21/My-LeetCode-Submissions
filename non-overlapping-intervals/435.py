"""Given an array of intervals intervals where intervals[i] = [starti, endi], return the minimum number of intervals you need to remove to make the rest of the intervals non-overlapping.

Note that intervals which only touch at a point are non-overlapping. For example, [1, 2] and [2, 3] are non-overlapping.

sort intervals 
Input: intervals = [[1,2],[2,3],[3,4],[1,3]]
becomes [[1,2], [1,3], [2,3], [3,4]]
integer to keep track of how many intervals removed
it always makes sense to remove the bigger interval because it can potentially overlap with other intervals, measure interval length with end - start
keep track of most recent interval, so start with [1,2]
loop through intervals starting at index 1
since [1,3] is overlapping and it's bigger than the most recent interval, it needs to be removed, however deleting it from the list changes the size of the list, so that's not feasible, instead, we can set its value in the list to be the most recent interval, so then the list starts with [[1,2], [1,2]]. Also increase the res count by 1. Do this for the rest of the elements and return the res count.

Actually, my rule for figuring out which interval to remove is wrong, I should be removing the interval with the later end time, since it'll overlap with other intervals after it."""


class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key = lambda i: i[0])
        most_recent = intervals[0]
        count = 0

        for i in range(1, len(intervals)):
            most_recent_end = most_recent[1]
            start,end = intervals[i]
            if start < most_recent_end: # one of the intervals should be removed
                if end > most_recent_end:
                    intervals[i] = [most_recent[0], most_recent_end]
                count += 1
            most_recent = intervals[i]
        
        return count
                    
                
            
        
"""You are given an array of meeting times intervals where intervals[i] = [starti, endi].

A person can attend all meetings if no two meeting intervals overlap. Meetings ending at time t and starting at time t do not overlap.

​​​​​​​Return true if a person can attend all meetings. Otherwise, return false.

0 <= intervals.length <= 10^4
intervals[i].length == 2
0 <= starti < endi <= 10^6

Input: intervals = [[0,30],[5,10],[15,20]]
Output: false

if two intervals ever overlap, return false, otherwise after all intervals are checked, return false. A brute force approach of comparing every interval against every other interval is O(n^2), however it makes to sort the intervals O(n lg n) and then compare adjacent intervals against each other. How do you compare intervals? For the most recent interval before the one you're on, check if the current interval has a start time that is less than the end of the most recent interval."""

class Solution:
    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:
        if len(intervals) == 0:
            return True

        intervals.sort(key = lambda i: i[0])
        most_recent = intervals[0]

        for i in range(1, len(intervals)):
            start, end = intervals[i]
            if start < most_recent[1]:
                return False
            most_recent = intervals[i]
        
        return True
    
        
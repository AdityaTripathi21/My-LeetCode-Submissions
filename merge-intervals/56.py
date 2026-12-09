"""Given an array of intervals where intervals[i] = [starti, endi], merge all overlapping intervals, and return an array of the non-overlapping intervals that cover all the intervals in the input.

1 <= intervals.length <= 10^4   -> smallish/med -> O(n) solution
intervals[i].length == 2
0 <= starti <= endi <= 10^4

makes sense to sort intervals because nearby intervals can potentially be merged
sorting is O(n lg n), so that's the TC, O(n) for the output list so that's the SC
to merge intervals, since the list is sorted, we consider the most recent interval in our output list, if the start of the interval we want to add is overlapping with the end of the most recent interval, we can merge intervals, otherwise just add a new separate interval
"""



class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key = lambda i: i[0])
        res = [intervals[0]]

        for start, end in intervals[1:]:
            most_recent_end = res[-1][1]

            if start <= most_recent_end:
                res[-1][1] = max(most_recent_end, end)
            else:
                res.append([start, end])
        
        return res

        
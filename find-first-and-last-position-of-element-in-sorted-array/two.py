"""Given an array of integers nums sorted in non-decreasing order, find the starting and ending position of a given target value.

If target is not found in the array, return [-1, -1].

You must write an algorithm with O(log n) runtime complexity.

0 <= nums.length <= 10^5
-10^9 <= nums[i] <= 10^9
nums is a non-decreasing array.
-10^9 <= target <= 10^9

brute force: look through the array for the first occurence and the last occurence, O(n)

since array is sorted, we need binary search

We can simply binary search for the target value, and if it's not found, we return[-1, -1]
However, if it's found, there's a few cases to consider:
target only appears once, so return [index, index]
we land on the starting value and have to find the ending value
we land on the ending value and have to find the starting value 
we land on a middle value and have to find either the end or the start

once we find target, that means m = target, so we should check what m - 1 is given it's not out of bounds, and also m + 1 given it's not of bounds. If m + 1 is diff, that means m is the last target, so we save that index for our last value, and that means we need to search between m and l. We also check if m - 1 is equal to target, if it is, that means it could be a middle value as well, if it's not, that means m is the only value, so we return [index, index]. In the case that m - 1 is also a target value, we set r = m - 1 and search from l to m - 1 again for our target value, and then we repeat this process until we find that m is a target and m - 1 is not equal to target. 

instead of this, we can binary search twice. We can search for the leftmost occurence and the right most occurence, if the first search returns -1, we return [-1,-1], otherwise we do a second search to find the rightmost occurence. """


class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        l = 0
        r = len(nums) - 1
        first = -1

        while l <= r:
            mid = (l + r) // 2
            
            if nums[mid] == target:
                first = mid
                r = mid - 1
            elif nums[mid] > target:
                r = mid - 1
            else:
                l = mid + 1
        

        if first == -1:
            return [-1, -1]

        l = 0
        r = len(nums) - 1

        last = -1

        while l <= r:
            mid = (l + r) // 2
            
            if nums[mid] == target:
                last = mid
                l = mid + 1
            elif nums[mid] > target:
                r = mid - 1
            else:
                l = mid + 1
        
        if last == -1:
            return [first, first]
        
        return [first, last]



                
            
        
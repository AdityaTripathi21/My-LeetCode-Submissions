"""There is an integer array nums sorted in ascending order (with distinct values).

Prior to being passed to your function, nums is possibly left rotated at an unknown index k (1 <= k < nums.length) such that the resulting array is [nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]] (0-indexed). For example, [0,1,2,4,5,6,7] might be left rotated by 3 indices and become [4,5,6,7,0,1,2].

Given the array nums after the possible rotation and an integer target, return the index of target if it is in nums, or -1 if it is not in nums.

You must write an algorithm with O(log n) runtime complexity.

[0, 1, 2, 4, 5, 6, 7] - original, target = 0
[1, 2, 4, 5, 6, 7, 0] - rotated

we know the first element is the start of the rotation, so elements will be increasing afterwards, we need to find the pivot, so where elements start decreasing. Once we find the pivot, we can easily figure out which part of the array the target is in. We need to binary search for the pivot, so if we find that the middle value is greater than the right, than means the pivot is in the right half, so search from l = m + 1 to r for the pivot and then otherwise the pivot is in the other half, however the middle value could be the pivot, so search from l to r = m."""


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        
        while l < r:
            m = (l + r) // 2

            if nums[m] > nums[r]:   # the pivot is in the right half
                l = m + 1
            else:
                r = m               # pivot is in left half, but m could still be pivot

        pivot = l

        if nums[pivot] <= target <= nums[-1]:
            l, r = pivot, len(nums) - 1
            
            while l <= r:
                m = (l + r)// 2

                if nums[m] == target:
                    return m
                elif nums[m] > target:
                    r = m - 1
                else:
                    l = m + 1
        
        else:
            l, r = 0, pivot - 1

            while l <= r:
                m = (l + r)// 2

                if nums[m] == target:
                    return m
                elif nums[m] > target:
                    r = m - 1
                else:
                    l = m + 1
        
        return -1
    





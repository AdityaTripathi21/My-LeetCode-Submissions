"""You are given a 1-indexed array of integers numbers that is already sorted in non-decreasing order.

Find two numbers such that they add up to a specific target number. Let these two numbers be numbers[index1] and numbers[index2] where 1 <= index1 < index2 <= numbers.length.

Return the indices of the two numbers index1 and index2 as an integer array [index1, index2] of length 2.

You may not use the same element twice.

Your solution must use only constant extra space.

2 <= numbers.length <= 3 * 10^4
-1000 <= numbers[i] <= 1000
numbers is sorted in non-decreasing order.
-1000 <= target <= 1000
The tests are generated such that there is exactly one solution.

brute force: two nested loops over the array, O(n^2), we can optimize this to linear time with two pointers since the array is sorted

l, r = 0, len(numbers) - 1
we keep moving l and r until they cross, but also we're guaranteed to find a solution so don't do anything outside of the loop. Also can't use the same element twice, so l and r cannot be equal to each other.

since we need constant space, rule out using maps like regular two sum. We sum up numbers[l] and numbers[r], and if it's equal to target, we found the elements and return [l + 1, r+ 1], if it's less, move l forward, if it's more, move r backwards. """


class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:     # type: ignore
        l, r = 0, len(numbers) - 1

        while l < r:
            curr_sum = numbers[l] + numbers[r]

            if curr_sum == target:
                return [l + 1, r + 1]
            elif curr_sum < target:
                l += 1
            else:
                r -= 1
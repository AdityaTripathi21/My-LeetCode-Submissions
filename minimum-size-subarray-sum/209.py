"""Given an array of positive integers nums and a positive integer target, return the minimal length of a subarray whose sum is greater than or equal to target. If there is no such subarray, return 0 instead.

Input: target = 7, nums = [2,3,1,2,4,3]
Output: 2
Explanation: The subarray [4,3] has the minimal length under the problem constraint.

1 <= target <= 10^9
1 <= nums.length <= 10^5    -> O(n)
1 <= nums[i] <= 10^4

brute force -> find all subarrays O(n^2), for each subarray find the sum O(n) and check if it's greater than or equal to k, keep track of smallest subarray. O(n^3), very inefficient.

We don't need to search every subarray, we can use sliding window and maintain pointers. Once you find a valid subarray, you keep shortening it to see if you can find a subarray which still has a sum of at least target."""

class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        best = len(nums) + 1
        l = 0
        curr = 0

        for r in range(len(nums)):
            curr += nums[r]
            
            while curr >= target:
                best = min(best, r - l + 1)
                curr -= nums[l]
                l += 1
        
        return 0 if best == len(nums) + 1 else best
        
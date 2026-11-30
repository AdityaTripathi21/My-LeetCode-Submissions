"""You are given an integer array nums consisting of n elements, and an integer k.

Find a contiguous subarray whose length is equal to k that has the maximum average value and return this value. Any answer with a calculation error less than 10^-5 will be accepted.

n == nums.length
1 <= k <= n <= 10^5
-10^4 <= nums[i] <= 10^4

brute force: find all subarrays equal to len k, O(n^2), and calculate the average, another O(n) operation, so O(n^3), super inefficient

maintain a sliding window with 2 pointers, l and r. We keep adding to the window by expanding rightwards so the len of the window = k, so r - l + 1 = k. We can use a variable to store the current maximum, and to avoid recomputing the average every single time, for ex: 1 + 12 - 5 - 6 = 2, 2/4 = 0.5, expanding rightward means subtracting 1 from the total and then adding 50, so 2 - 1 + 50 = 51, 51/4 = 12.75. This is a constant time O(1) operation. Also we don't need to add to the array length until it's equal to k, because we can set the r pointer to be at k - 1. We keep going until r is out of bounds, or when r = len(nums)."""




class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        l = 0
        r = k - 1
        curr = sum(nums[:k])
        best = curr

        while r < len(nums) - 1:
            curr -= nums[l]
            l += 1
            r += 1
            curr += nums[r]
            best = max(curr, best)
        
        return best/k
            
        
        
"""Given an array of integers nums and an integer k, return the total number of subarrays whose sum equals to k.

A subarray is a contiguous non-empty sequence of elements within an array.

1 <= nums.length <= 2 * 10^4
-1000 <= nums[i] <= 1000
-10^7 <= k <= 10^7

brute force: count every single subarray which is O(n^2) because you start with n subarrays from the first element, n - 1 from the 1st, and so on, until you get to the last element which is just 1 subarray, so that's n + n - 1 + n - 2 + ... + 1 = roughly n^2 subarrays. Now checking if each of these subarrays equal k is another O(n) operation, so that's O(n^3) TC. 

A lot of sums get recalculated, so we can optimize this by using prefix sums, where we have an array that keeps track of the running sum. Building this takes O(n) time since we just make one pass through the array, however we still have to check each subarray and see if it equals to k, so that's still O(n^2), however you can use a map for O(1) lookups for earlier prefix sums which gives us O(n) TC. 

I want p[end] - p[start] = k, so p[start] = p[end] - k. Ex: nums = [2, -1, 3], k = 2, so p = [0, 2, 1, 4]
p[end] = 4, so I want p[start] = 4 - 2 = 2, so I look if 2 is already in the map, and if it is, I know I have a valid subarray, and there could be multiple occurences of 2, so you have to store all of them and add to the result. We include 0 in the map because we need it to count subarrays starting at index 0. """

class Solution: 
    def subarraySum(self, nums: List[int], k: int) -> int:  # type: ignore
        prefix = [0] * (len(nums) + 1)
        freq_map = {0: 1}
        res = 0

        for i, num in enumerate(nums):
            prefix[i + 1] = prefix[i] + nums[i]
            current = prefix[i + 1]

            res += freq_map.get(current - k, 0)
            freq_map[current] = freq_map.get(current, 0) + 1

        return res
        
        """# [2, 1, 3]
        prefix[1] = 0 + 2 
        curr = prefix[1] = 2

        looking for curr - k = 2 - 2 = 0, and 0 has a freq of 1, so add 1 to res
        freq_map[2] = 1
        prefix[2] = 2 - 1 = 1
        curr = 1
        looking for curr - k = 1 - 2 = -1, not in map, so add 0
        freq_map[1] = 1

        and so on"""

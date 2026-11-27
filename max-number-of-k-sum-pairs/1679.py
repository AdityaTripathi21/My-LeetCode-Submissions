"""You are given an integer array nums and an integer k.

In one operation, you can pick two numbers from the array whose sum equals k and remove them from the array.

Return the maximum number of operations you can perform on the array.

1 <= nums.length <= 10^5    -> small/medium-ish
1 <= nums[i] <= 10^9        -> medium
1 <= k <= 10^9              -> medium

brute force: find all pairs of numbers O(n^2), checking if they sum to k is O(1) but do it n^2 times, so the total TC is just O(n^2), def need to optimize to O(n)

Since we need quick lookups, we can use hash maps, and we can use hashmaps by figuritng out complements, so if I'm at 1, and k = 5, the complement is 4, and I check the map and see if 4 is in it, if it is, I can make one pair, and 4 needs to be removed from the map and I also don't add 1 to the map, otherwise, add 1 to the map, and this would be O(n)

Note: did not know hash map keys could have negative values. seems kinda obvious now

"""

class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:    # type: ignore
        freq_map = {}
        res = 0

        for num in nums:
            complement = k - num
            if freq_map.get(complement, 0) > 0:
                freq_map[complement] -= 1
                res += 1
            else:
                freq_map[num] = freq_map.get(num, 0) + 1

        return res
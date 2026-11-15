"""Given an integer array nums and an integer k, return the k most frequent elements. You may return the answer in any order.

Input: nums = [1,1,1,2,2,3], k = 2

Output: [1,2]

1 <= nums.length <= 10^5    -> med
-104 <= nums[i] <= 10^4 -> smallish/med
k is in the range [1, the number of unique elements in the array].
It is guaranteed that the answer is unique.

algorithm must be better than O(n log n) -> linearithimic
initialize res array of size k
how to count most frequent elements? use map which keeps track of freq of elements
use O(n) time and O(n) space, however still need to sort freq map, select top k frequencies

so [1, 1, 1, 2, 2, 3] becomes {1: 3, 2: 2, 3: 1}
afterwards, we still need to select the top k frequencies, put all frequencies into buckets
so the bucket would be built like this:

freq    numbers
0       []
1       [3]
2       [2]
3       [1]

afterwards you have your res and you loop through the buckets in descending order 
keep in mind buckets needs to have n + 1 length because a number can appear n times, and we need to use the frequency directly as the index, so if we have [7, 7, 7], the freq of 7s is 3, and we need to store buckets[3], so we would need n + 1 in length.

TC is O(n + k), but since k <= n, TC is O(n). The total amount of bucket checks is at most n, and we take k numbers.
"""


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:   # type: ignore

        # build freq_map
        freq_map = {}
        for num in nums:
            freq_map[num] = freq_map.get(num, 0) + 1
        
        # build buckets
        buckets = [[] for _ in range(len(nums) + 1)]
        
        for num, freq in freq_map.items():
            buckets[freq].append(num)
        
        res = []
        for freq in range(len(nums), 0, -1):
            for num in buckets[freq]:
                res.append(num)
                if len(res) == k:
                    return res
        
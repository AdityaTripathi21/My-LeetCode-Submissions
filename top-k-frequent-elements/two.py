"""Given an integer array nums and an integer k, return the k most frequent elements. You may return the answer in any order.

Input: nums = [1,1,1,2,2,3], k = 2

Output: [1,2]

1 <= nums.length <= 10^5    -> small/mediumish
-104 <= nums[i] <= 10^4     -> small
k is in the range [1, the number of unique elements in the array].
It is guaranteed that the answer is unique.

brute force solution: get every distinct value using a set, afterwards count how many times that distinct value appears, and then you sort the values and take the first k. 
Getting every distinct value could be O(n) operation if every value is distinct
counting how many times a distinct value appears is O(n * d) because for every distinct value, you have to scan the entire list. Sorting is O(d log d) because you merge distinct values together in descending order, and you process d items every round for lg d rounds. Taking the first k is just O(k). So in the worst case, if n = d, so if every value is distinct, the TC is O(n^2).

So obviously the thing to optimize is the O(n * d) operation, so we need to count everything in one pass, and we can do that with a freq map which turns it to O(n), but sorting still takes O(n lg n). Every frequency is bounded from 1 to n, so maybe we can sort on the frequencies instead. So for this, we can use bucket sort, but instead of being bounded by the values, it's bounded by the frequencies, because you can have a tiny array with a huge range. 
Use bucket sort to iterate on the frequencies in descending order. Once you collect all the frequencies, put it into an array where the frequency is the bucket index, and the value is the elements at that frequency.
The TC is O(n + d) because you have n frequencies, and then you have d distinct values across all n frequencies, so the total work is O(n + d), but since d <= n, TC is simplified to O(n)"""

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:   # type: ignore
        freq_map = {}

        for num in nums:
            freq_map[num] = freq_map.get(num, 0) + 1
        
        buckets = [[] for _ in range(len(nums) + 1)]

        for num, count in freq_map.items():
            buckets[count].append(num)
        
        res = []
        
        for frequency in range(len(buckets) - 1, 0, -1):
            for num in buckets[frequency]:
                res.append(num)
                if len(res) == k:
                    return res


        
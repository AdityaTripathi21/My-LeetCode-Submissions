"""Given an integer array nums, return an array answer such that answer[i] is equal to the product of all the elements of nums except nums[i].

The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.

You must write an algorithm that runs in O(n) time and without using the division operation.

nums = [1,2,3,4]
[24,12,8,6]

2 <= nums.length <= 10^5    -> smallish/med
-30 <= nums[i] <= 30
The input is generated such that answer[i] is guaranteed to fit in a 32-bit integer.

brute force: iterate over all n elements, and for each element, multiply all the numbers if the number you're iterating over isn't that number, so that's O(n^2).

prefix multiplication ?? 
instead of using 0, we have to use 1 as the starting index, so it would be like [1, 1, 2, 6, 24]
maybe we can go the other way as well, so [1, 4, 12, 24, 24]

[1, 2, 3, 4]
[1, 1, 2, 6, 24] 
[1, 4, 12, 24, 24]

1st entry should be 24 -> 4 * 3 * 2, and we can find that using the 2nd to last entry of the 2nd array
2nd entry should be 12 -> 1 * 3 * 4, and we can find that using the 12 from the 2nd array and multiplying it by the 2nd entry from the 1st array
3rd entry should be 8 -> 1 * 2 * 4, and we can find that by multiplying the 3rd entry of the 1st array by the 2nd entry of the 2nd array, so the pattern is like this, to find answer[i], you take the prefix value before i gets multiplied so prefix[i], and then you find the suffix before it as well, so suffix[i - 1], and obviously there's edge cases for the 1st and last value in the array, but I think this is the gist of it

so answer[i] = prefix[i] * suffix[n - i - 1]
why n - i - 1? because if you want the answer at index i, suffix should give you the multiplication of the elements from i + 1 to n - 1, so it should be (n - 1) - (i + 1) - 1 = n - i - 1."""


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        answer = [0] * len(nums)
        prefix = [1] * (len(nums) + 1)
        suffix = [1] * (len(nums) + 1)

        n = len(nums)
        for i in range(n):
            prefix[i + 1] = prefix[i] * nums[i]
            suffix[i + 1] = suffix[i] * nums[n - 1 - i]
            
        for i in range(n):
            answer[i] = prefix[i] * suffix[n - i - 1]
        
        return answer

            
        
            
        
"""You are given an array nums with n objects colored red, white, or blue, sort them in-place so that objects of the same color are adjacent, with the colors in the order red, white, and blue.

We will use the integers 0, 1, and 2 to represent the color red, white, and blue, respectively.

You must solve this problem without using the library's sort function.

0 - red
1 - white
2 - blue

array will be sorted in ascending order, so 0s first, 1s, and then 2s

n == nums.length   
1 <= n <= 300   -> very small
nums[i] is either 0, 1, or 2.

brute force: any sorting algorithm that's O(n^2) like bubble sort or selection sort
we can use counting sort and it'll run in O(n + k) time, but since k = 3 here, it'll be effectively O(n) with O(k) SC which is basically O(1). The algorithm is linear because you're just making a pass through the list and not comparing elements directly against each other. Counting sort is good for sorting integers.

First step: count the number of 0s, 1s, and 2s and store it into an array of len 3
Second step: write these numbers into the original array"""

class Solution:
    def sortColors(self, nums: list[int]) -> None:
        counts = [0] * 3

        for num in nums:
                counts[num] += 1

        i = 0
        for color, count in enumerate(counts):
            for _ in range(count):
                nums[i] = color
                i += 1


        
        
"""Given n non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.

n == height.length
1 <= n <= 2 * 10^4  -> smallish - > O(n) TC
0 <= height[i] <= 10^5

height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
Explanation: The above elevation map (black section) is represented by array [0,1,0,2,1,0,1,3,2,1,2,1]. In this case, 6 units of rain water (blue section) are being trapped.

brute force: for each index i, scan left to find left max, scan right to find right max, and then add this amount to the total, so max(0, min(left_max, right_max) - height[i]).

the height at an index is represented by the element
the 0th index and the last index cannot store any water because there's always walls with a height of 0 to the left and to the right.
the amount of water stored at an index is determined by the height to the left and to the right. 
so let's say the height at the current index is 1, the height to the left is 2 and the height to the right is also 2, that means I can store (2 - 1) units of water, if the height to the right was 3, I'm limited by the smaller height, so I can still only store one unit of water. However the heights won't be immediately to the left or to the right, so let's say in the example the height at index 5 is 0, the height at index 3 is 2, and the height at index 7 is 3, so then the water I can store is min(height to the left, height to the right) - height at current index. More specifically we're looking for the greatest height seen to the left of whatever index and the greatest height to the right. 

we can store the max we've seen to the left in an array and the max we've seen to the right in an array, and we can do this in 2 passes of the height array by iterating forwards once and backwards once. This is also O(n) space, and we can further optimize it to O(1) with two pointers. We start with l, r = 0, len(height) - 1. You use the 2 pointers to keep track of the left_max and the right_max. We still keep track of left max and right max, and once we compare the 2 to find the minimum between them, we move the smaller pointer inward because there could be potentially a greater max in the middle, and we can do this because the water is capped by the smaller max."""

class Solution:
    def trap(self, height: list[int]) -> int:
        left_max, right_max = 0, 0
        l, r = 0, len(height) - 1
        total = 0

        while l <= r:
            left_max = max(left_max, height[l])
            right_max = max(right_max, height[r])
            
            if left_max <= right_max:
                total += left_max - height[l]
                l += 1
            else:
                total += right_max - height[r]
                r -= 1

        return total

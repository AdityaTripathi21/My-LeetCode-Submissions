"""You are given an integer array height of length n. There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).

Find two lines that together with the x-axis form a container, such that the container contains the most water.

Return the maximum amount of water a container can store.

Notice that you may not slant the container.

height = [1,8,6,2,5,4,8,3,7]
Output: 49
Explanation: The above vertical lines are represented by array [1,8,6,2,5,4,8,3,7]. In this case, the max area of water (blue section) the container can contain is 49.

observation: container area is bound by line with less height of the two
Brute force: try every single combo, O(n^2), can definitely optimize to O(n) because we can rule out multiple pairs at once

we can use two pointers with l and r, where l starts at 0 and r starts at len(height) - 1. Notice that the height is capped by whichever line is shorter, so the only thing that can change is the width. If we keep the smaller of the two heights, we can only move the other pointer and can only get a smaller width, which minimizes the area, so we can safely move the pointer which has a shorter height every time, we can be greedy in our approach. We can just record the area and keep moving the shorter pointer, if they're both the same height, we can move either one."""




class Solution:
    def maxArea(self, height: list[int]) -> int:
        l, r = 0, len(height) - 1
        best = 0

        while l < r:
            shorter = min(height[l], height[r])
            area = shorter * (r - l)
            best = max(area, best)

            if height[l] <= height[r]:
                l += 1
            else:
                r -= 1
        return best

        
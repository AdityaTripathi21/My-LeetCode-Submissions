"""You are given an integer array nums. You are initially positioned at the array's first index, and each element in the array represents your maximum jump length at that position.

Return true if you can reach the last index, or false otherwise.

brute force solution is O(n^n) where from every element you try every single value from 0 to nums[i]
optimize to O(n) with greedy. Only have to reach the end, so if we can reach the end from a previous index, that new index becomes the goal, so we just keep moving the goal post until the goal is at the start, basically it just makes the problem smaller.

"""

class Solution:
    def canJump(self, nums: list[int]) -> bool:
        goal = len(nums) - 1
        
        for i in range(len(nums) - 2, -1, -1):
            if i + nums[i] >= goal:
                goal = i
        
        return not goal
        
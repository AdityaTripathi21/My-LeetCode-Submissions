"""You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed. All houses at this place are arranged in a circle. That means the first house is the neighbor of the last one. Meanwhile, adjacent houses have a security system connected, and it will automatically contact the police if two adjacent houses were broken into on the same night.

Given an integer array nums representing the amount of money of each house, return the maximum amount of money you can rob tonight without alerting the police.

1 <= nums.length <= 100 - > small, high TC
0 <= nums[i] <= 1000 -> small, high TC

Input: nums = [2,3,2]
you can rob house 1, but can't rob house 3 like house robber I because it's adjacent cause all the houses are circular. You can choose to skip and go to house 2, which is 3, and at house 2, you can only rob it and not 2 houses before because that house doesn't exist. You can also choose to skip and go to house 3 which has a value of 2.

Input: nums = [1,2,3,1]
rob house 1, -> 1, go to house 3
skip house 1 -> , go to house 2

rob house 2, -> 2, go to house 4
skip house 2, go to house 3

rob house 3, -> 3 + house1 - > 3 + 1 = 4, can't go to any other house
skip house 3, -> go to house 4

rob house 4 -> 1 + house2 -> 1 + 2 = 3, can't go to any other house
skip house 4, can't go to any other house

there's 2 cases to consider, since house[1] and house[n] can't be robbed together, we can only rob from house[1] to house[n - 1] or from house[2] to house[n], so now this is just 2 house robbers and we return the max."""

class Solution:
    def rob(self, nums: List[int]) -> int:  # type: ignore
        n = len(nums)
        next_one, next_two = 0, 0
        first, second = 0, 0

        if n == 1:
            return nums[0]

        for i in range(n - 1, 0, -1):
            curr = max(nums[i] + next_two, next_one)
            next_two = next_one
            next_one = curr
        first = next_one
        
        next_one, next_two = 0, 0
        for i in range(n - 2, -1, -1):
            curr = max(nums[i] + next_two, next_one)
            next_two = next_one
            next_one = curr
        second = next_one

        return max(first, second)

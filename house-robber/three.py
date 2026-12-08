"""You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed, the only constraint stopping you from robbing each of them is that adjacent houses have security systems connected and it will automatically contact the police if two adjacent houses were broken into on the same night.

Given an integer array nums representing the amount of money of each house, return the maximum amount of money you can rob tonight without alerting the police.

1 <= nums.length <= 100
0 <= nums[i] <= 400

small input -> large TC

at every index, we have 2 choies -> 
take that house and go to the i + 2 house
skip that house and go to i + 1 house

recurrence relation -> F(i) = max(F(i - 1), nums[i] + F(i - 2))
base case -> F(-1) = 0, F(-2) = 0
ex: [1, 2, 3, 1], F(0) = max(F(-1), 1 + F(-2)) = max(0, 1 + 0) = 1
F(1) = max(F(0), 2 + F(-1)) = max(1, 2 + 0) = 2
F(2) = max(F(1), 3 + max(0)) = max(2, 3 + 1) = 4
by the end, F(len(nums) - 1) will store the max money you can rob
define array of size len(nums) 
at the end, return dp[len(nums) - 1] or just dp[-1]

in the code, you can handle base cases differently by starting loop from index 2

recursive backtracking -> for each index, you can either choose to rob that house, or skip to the next house, so for index 0, you can choose to skip it or rob it, and at every index, we want to find the maximum money we can steal from that. And from every other index, we want to find the max money we can get at that index also, which comes from either the max at the index before it, or robbing that index plus the max from the index 2 before.

Index    0  1  2
Money    2  7  9
index 0 max - > 2, index 1 max -> 7, index 2 max -> 11 because 9 + 2. 


"""

class Solution:
    def rob(self, nums: List[int]) -> int:  # type: ignore
        memo = {-1: 0, -2: 0}

        def maxAtHouse(i):
            if i not in memo:
                memo[i] = max(maxAtHouse(i - 1), nums[i] + maxAtHouse(i - 2))
            return memo[i]
        
        return maxAtHouse(len(nums) - 1)




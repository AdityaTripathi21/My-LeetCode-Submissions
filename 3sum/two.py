"""Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.

Notice that the solution set must not contain duplicate triplets.

Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]
Explanation: 
nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.
nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.
nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.
The distinct triplets are [-1,0,1] and [-1,-1,2].
Notice that the order of the output and the order of the triplets does not matter.

brute force: check every single triplet possible O(n^3) since we need 3 nested loops. 
we can optimize to O(n^2) by sorting the array, and we can do this since we're asked to return elements and not the indicies.
Sorting takes O(n lg n) cost. Ex: [-1, 0, 1, 2, -1, -4] becomes [-4, -1, -1, 0, 1, 2]
we need 3 numbers (x, y, z) such that their sum = 0, so x + y + z = 0. We can convert this problem to Two Sum II, where we fix one of the numbers, and we want to find two numbers such that their sum is equal to the negative of this number, so it becomes Two-Sum II where k = the negative of one of the fixed numbers, and to find all triplets, we have to do this for every single number in the list, we start from the beginning, and we stop two numbers out, so the last valid index would be len(nums) - 3, so we iterate from 0 to len(nums) - 2.

We also have to make sure we only add distinct triplets to the res, so if we already have [-1, 0, 1], there's an additional -1 in the list, so we have to make sure that -1 also doesn't get counted to form another triple. For this, if nums[i] == nums[i - 1], skip this iteration cause the previous iteration of i already searched for all the valid triplets. Also for l and r, if there are any copies between them, they must also be skipped because once we get a distinct triple, we don't want duplicate values, so if the values of l and r equal, just skip past them, but also make sure l < r because we want to prevent out of bounds errors and we still want distinct pairs left to check."""


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res = []
        nums = sorted(nums)

        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            l, r = i + 1, len(nums) - 1
            k = -nums[i]

            while l < r:
                if nums[l] + nums[r] == k:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1

                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                    while l < r and nums[r] == nums[r + 1]:
                        r -= 1
                
                elif nums[l] + nums[r] < k:
                    l += 1
                
                else:
                    r -= 1
        return res
                
            
            

        
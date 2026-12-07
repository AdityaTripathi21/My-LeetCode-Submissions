"""Given a collection of candidate numbers (candidates) and a target number (target), find all unique combinations in candidates where the candidate numbers sum to target.

Each number in candidates may only be used once in the combination.

Note: The solution set must not contain duplicate combinations.

1 <= candidates.length <= 100
1 <= candidates[i] <= 50
1 <= target <= 30

choices -> take element at index or not take
constraints -> elements in current path must sum to target or exceed target, keep track of running sum, can't use same index more than once in combination
base case -> elements sum to target or end of list
backtracking -> remove element and store new paths

to avoid duplicates, we can sort the array in O(n lg n) so then all duplicate values are next to each other, afterwards, we can simply skip to the next distinct value"""

class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        res = []

        def helper(index, path, total):
            if total == target:
                res.append(path[:])
                return
            if total > target or index == len(candidates):
                return
            
            # choice 1 - take index
            total += candidates[index]
            path.append(candidates[index])
            helper(index + 1, path, total)
            path.pop()
            total -= candidates[index]

            # choice 2 - skip index
            while index < len(candidates) - 1 and candidates[index + 1] == candidates[index]:
                index += 1
            helper(index + 1, path, total)
        
        helper(0, [], 0)
        return res

            

        
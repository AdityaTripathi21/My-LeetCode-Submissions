class Solution:
    def maxSubArray(self, nums: List[int]) -> int:  # type: ignore
        max_sum = -inf # type: ignore
        cur_sum = 0

        for num in nums:
            cur_sum += num
            max_sum = max(cur_sum, max_sum)
            
            if cur_sum < 0:
                cur_sum = 0
            
        return max_sum

        """
        kadane's algorithm
        if the current sum is negative, we know that it won't help 
        our future sum, so restart it, and that's basically it
        at every index, just add to the current sum, and if it's greater than
        the max, set the max to that
        """

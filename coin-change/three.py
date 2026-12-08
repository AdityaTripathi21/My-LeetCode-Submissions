"""You are given an integer array coins representing coins of different denominations and an integer amount representing a total amount of money.

Return the fewest number of coins that you need to make up that amount. If that amount of money cannot be made up by any combination of the coins, return -1.

You may assume that you have an infinite number of each kind of coin.

Input: coins = [1,2,5], amount = 11
Output: 3
Explanation: 11 = 5 + 5 + 1

1 <= coins.length <= 12
1 <= coins[i] <= 2^31 - 1
0 <= amount <= 10^4

recurrence relation => dp[i] where dp[i] represents the min amount of coins to make amount i
the min amount of coins isn't made from a greedy algorithm
dp[i] = min(dp[i-x]) + 1 for x in coins
base case -> dp[0] = 0
dp[i] starts at infinity because we don't know if we can make these amounts yet
if dp[n] is still inf at the end, that means we can't make that amount, return -1"""

"""you can use each coin as many times as you want, and at each coin, you can choose to take or skip. 
Ex: 
[1, 2, 5], 11
Take 1, need to make 10, can choose to take 1 again or skip
keep going until I need to make 0. I know that the only way to make 0 is just 0, by doing nothing, that will be the base case. We need to break down the problem until we only need to make 0, so keep decreasing amount each time we take a coin. However, we also need to keep track of the minimum number of coins we take. 

At each take, we can choose to take the coin again.
The recursive function should return the fewest number of coins it takes to make an amount"""

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int: # type: ignore
        memo = {}

        def numberOfWaysToMakeAmount(i, remaining):
            if remaining == 0:
                return 0

            if remaining < 0 or i == len(coins):
                return inf # type: ignore
            
            key = (i, remaining)
            if key not in memo:
                take = 1 + numberOfWaysToMakeAmount(i, remaining - coins[i])
                skip = numberOfWaysToMakeAmount(i + 1, remaining)
                memo[key] = min(take, skip)
            

            return memo[key]

        res = numberOfWaysToMakeAmount(0, amount)
        return -1 if res == inf else res # type: ignore

        
        
        
                
        
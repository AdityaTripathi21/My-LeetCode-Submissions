"""Koko loves to eat bananas. There are n piles of bananas, the ith pile has piles[i] bananas. The guards have gone and will come back in h hours.

Koko can decide her bananas-per-hour eating speed of k. Each hour, she chooses some pile of bananas and eats k bananas from that pile. If the pile has less than k bananas, she eats all of them instead and will not eat any more bananas during this hour.

Koko likes to eat slowly but still wants to finish eating all the bananas before the guards return.

Return the minimum integer k such that she can eat all the bananas within h hours.

Input: piles = [3,6,7,11], h = 8

Output: 4

Explanation:

At a speed of 4 bananas per hour, Koko takes 1, 2, 2, and 3 hours to finish the respective piles, totaling 8 hours.

1 <= piles.length <= 10^4
piles.length <= h <= 10^9
1 <= piles[i] <= 10^9

koko is guaranteed to eat all the bananas within the time frame because h >= piles.length

the slowest koko can eat is 1 banana per hour and the fastest she can eat is the maximum of the array per hour so that's k from 1 to max(piles). We need to find the minimum between this range such that koko is able to eat all the bananas within h hours.

brute force: Iterate from 1 to max(piles) and try every single value, trying a value is a O(n) operation because you have to iterate through the entire array to find out how long it takes for that value. That's O(n * max(piles)) TC. 

However, once we find a value that works, we can rule out every value after it, and we only want to check values that come before it to see if we can find one that's even lower. If we find a value that doesn't work, we know every value before it also doesn't work, and we need to search in the other half. This means we can use binary search. 

So we need to find the max, which takes O(n), so we search from 1 - max, call that distance M.
Binary search takes O(log M) time to find the min, and checking each speed takes O(n) time because we iterate through the entire array, so that's O(n + n log M) = O(n log M)."""





class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        pile_max = max(piles)
        l = 1
        r = pile_max

        while l < r:
            m = (l + r) // 2
            cur = 0
            for pile in piles:
                if m >= pile:
                    cur += 1
                else:
                    cur += -(pile // -m)
            if cur <= h:     # value we found works, so we search in the left half
                r = m
            else:           # value we found doesn't work, so search in the right half
                l = m + 1
        
        return l
                
                

        
"""Given two strings s1 and s2, return true if s2 contains a permutation of s1, or false otherwise.

In other words, return true if one of s1's permutations is the substring of s2.

Input: s1 = "ab", s2 = "eidbaooo"
Output: true
Explanation: s2 contains one permutation of s1 ("ba").

1 <= s1.length, s2.length <= 10^4 -> O(n)
s1 and s2 consist of lowercase English letters.

brute force: s1 has len(s1)! permutations. Let m = len(s1). Using the contains method for s2, we can check every single one of these permutations, and this is O(m!) TC, which is very inefficient. 

The first thing we can optimize is generating all the permutations, we know that every single permutation when sorted is the same string, and we can use the character counts instead. So we could generate a frequency map for s1, and once we have that, we just check every single len(s1) window of s2 by sliding a fixed window. We can use another map for this window and just compare the two maps. """

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        one_map = {}

        for char in s1:
            one_map[char] = one_map.get(char, 0) + 1
        
        l = 0
        r = len(s1) - 1
        two_map = {}
        
        for i in range(l, r + 1):
                two_map[s2[i]] = two_map.get(s2[i], 0) + 1
        
        if two_map == one_map:
                return True 
        
        while r < len(s2) - 1:
            two_map[s2[l]] -= 1
            if two_map[s2[l]] == 0:
                del two_map[s2[l]]

            l += 1

            r += 1
            two_map[s2[r]] = two_map.get(s2[r], 0) + 1

            if two_map == one_map:
                return True
        
        return False
        
        
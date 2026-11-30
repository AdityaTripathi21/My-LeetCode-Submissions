"""Given a string s, find the length of the longest substring without duplicate characters.

Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3. Note that "bca" and "cab" are also correct answers.

0 <= s.length <= 10^5
s consists of English letters, digits, symbols and spaces.

brute force: There are n^2 substrings, and for checking whether each substring contains duplicates is O(n) with O(n) SC because you can use a set. You can use a variable to keep track of the longest length seen so far, so that's O(n^3).

we can use sliding window approach to stop checking every single substring and just move the window along the entire string which is O(n), because we'll end up checking every single element. We do this because once we know a substring is invalid, there's no need to keep checking further and we can just move the window along. 
To check for duplicates, we can use a set. The SC is O(n) because it can potentially hold every single element. Once we find a duplicate, we keep moving the left pointer along until there's no duplicates left. We keep track of the longest substring using r - l + 1. The set also holds all the letters in the current window"""

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        best = 0
        l = 0
        r = 0
        dup_set = set()

        while r < len(s):
            while s[r] in dup_set:
                dup_set.remove(s[l])
                l += 1
            
            dup_set.add(s[r])
            best = max(best, r - l + 1)
            r += 1

        return best

        
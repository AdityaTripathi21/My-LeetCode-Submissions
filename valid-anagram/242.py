"""Given two strings s and t, return true if t is an anagram of s, and false otherwise.
Input: s = "anagram", t = "nagaram"

Output: true

brute force: sort both strings which is O(n lg n) and just check if they're equal, very inefficient
build freq map which is O(n) and then compare them, more efficient"""





class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_map = {}
        t_map = {}

        for s_char in s:
            s_map[s_char] = s_map.get(s_char, 0) + 1

        for t_char in t:
            t_map[t_char] = t_map.get(t_char, 0) + 1

        return s_map == t_map
        
        
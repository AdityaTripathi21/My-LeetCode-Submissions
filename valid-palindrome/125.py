"""A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.

Given a string s, return true if it is a palindrome, or false otherwise.

first thing -> clean the string, turn all uppercase into lowercase, remove all non-alphanumeric characters
brute force: make a copy of the string O(n) SC, reverse it, O(n) TC, and compare the two. Two pointers optimizes SC to O(1).


use two pointers l and r, l = 0, r = len(nums) - 1, while l and r are equal, keep moving them towards each other, so increment l and decrement r. When they cross, so l > r, return True because all pairs have been checked. If even one time they aren't equal, return False. O(n) TC and O(1) SC. """


class Solution:
    def isPalindrome(self, s: str) -> bool:
        chars = []

        for char in s:
            if char.isalnum():
                chars.append(char.lower())

        cleaned = "".join(chars)

        l, r = 0, len(cleaned) - 1

        while l < r:
            if cleaned[l] != cleaned[r]:
                return False
            l += 1
            r -= 1
        return True

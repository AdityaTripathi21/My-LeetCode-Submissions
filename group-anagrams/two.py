"""Given an array of strings strs, group the anagrams together. You can return the answer in any order.

Input: strs = ["eat","tea","tan","ate","nat","bat"]

Output: [["bat"],["nat","tan"],["ate","eat","tea"]]

Input: strs = [""]

Output: [[""]]

1 <= strs.length <= 10^4    -> small
0 <= strs[i].length <= 100  -> small
strs[i] consists of lowercase English letters.

algo needs to be efficient, so prob O(n) time or better
how to group anagrams together? what makes an anagram?
how do I determine if two words belong in the same group? Anagrams when sorted should have the same spelling
however, sorting takes O(n log n) time, so we need something better. maybe we could use a freq map, 
for every word, use a map to determine character counts, so eat becomes {e: 1, a: 1, t: 1}, and tea would have the same freq map, so it would be identical. so while looping through the characters. 

basically using a frequency counter is the right idea, but you can't use a map because to group the anagram groups you need efficient look up to find the right one, so we use a map for that, and also a map can't be a key because it's mutable, so we need something immutable so we use a tuple. so then the map ends up being the tuple as the key with a list of words as its values, and at the end you just return the map's values."""



class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}

        for word in strs:
            counts = [0] * 26

            # counting freq
            for char in word:
                index = ord(char) - ord("a")
                counts[index] += 1
            
            # convert to tuple
            key = tuple(counts)

            if key not in groups:
                groups[key] = []
            groups[key].append(word)
            
        
        return list(groups.values())

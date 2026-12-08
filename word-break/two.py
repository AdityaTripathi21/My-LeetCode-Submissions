"""Given a string s and a dictionary of strings wordDict, return true if s can be segmented into a space-separated sequence of one or more dictionary words.

Note that the same word in the dictionary may be reused multiple times in the segmentation.

1 <= s.length <= 300 -> very small, high TC
1 <= wordDict.length <= 1000 -> very small, high TC
1 <= wordDict[i].length <= 20
s and wordDict[i] consist of only lowercase English letters.
All the strings of wordDict are unique.

brute force: for s, try every single word in wordDict. If it works, that means we can break down the string into a smaller string, so for s = "leetcode", wordDict = ["leet","code"], we would try leet, and break down s into "code" and then try again. For every word in word dict, you have 2 actions, taking or skipping. However it shouldn't be thought of like that, because if you can take a word, you should always take it because it shortens the string, and there's no constraint for returning the min amount of words it takes to break a word up. 

So for every s, check for every word in wordDict. Let x = len(word), so check if s[:x] == word, if it is, we can break down s into s[x:], and then recurse again. If we can't, try other words. If the len of the word is 0, that means we can return True."""

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:   # type: ignore
        memo = {}
        def canBreak(s):
            if not s:
                return True
            
            if s in memo:
                return memo[s]
            
            for word in wordDict:
                x = len(word)
                if s[:x] == word and canBreak(s[x:]):
                    memo[s] = True
                    return True


            memo[s] = False
            return memo[s]
        
        return canBreak(s)
        
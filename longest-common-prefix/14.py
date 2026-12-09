"""Write a function to find the longest common prefix string amongst an array of strings.
If there is no common prefix, return an empty string "".

1 <= strs.length <= 200
0 <= strs[i].length <= 200
strs[i] consists of only lowercase English letters if it is non-empty.
if strs is only one string, return that string

we have to go through all strings, so O(n) TC at least. 
also have to make comparisons against strings, and comparing against other strings take O(n). 
we can find the shortest string in O(n) time.


Input: strs = ["flower","flower","flower"]
shortest = flow, remember index, 1"""






class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        def compare(s, t):
            if len(s) == 0 or len(t) == 0:
                return ""
            
            res = ""
            for i in range(min(len(s), len(t))):
                if s[i] == t[i]:
                    res += s[i]
                else:
                    return res
            
            return res

        
        if len(strs) == 1:
            return strs[0]
        
        shortest = strs[0]
        index = 0
        for i in range(0, len(strs)):
            if len(strs[i]) < len(shortest):
                shortest = strs[i]
                index = i
        
        res = ""
        
        for i in range(0, len(strs)):
            if i == index:
                continue
            res = compare(shortest, strs[i])
            shortest = res
            
        return shortest
            
            

        
        
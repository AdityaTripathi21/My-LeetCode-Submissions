"""Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.

An input string is valid if:

Open brackets must be closed by the same type of brackets.
Open brackets must be closed in the correct order.
Every close bracket has a corresponding open bracket of the same type.

1 <= s.length <= 10^4
s consists of parentheses only '()[]{}'.

Brute force solution: Scan all adjacent pairs and remove them. You scan for a matching pair, delete it and keep repeating until the string is empty. So you have two pointers, i and i + 1, if i and and i + 1 are matching, remove them, and this also shifts the rest of the string by 2 indices each time, so every single time you find a valid pair, you'll end up shifting (n - 2) + (n - 4) + (n - 6) + ... 2 + 0 characters, which is about O(n^2). 

We can use a stack to optimize this to O(n). A stack is LIFO, so the the last element is the first to be removed, we can use this to our advantage because we only push opening brackets to the stack, so when we find a closing bracket that matches, we pop that value. At the end, if the stack is empty, return True. 

"""



class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        paren_map = {'{': '}', '(': ')', '[': ']'}

        for char in s:
            if char in paren_map:
                stack.append(char)
            else:
                if stack and paren_map[stack[-1]] == char:
                    stack.pop()
                else:
                    return False
        
        if len(stack) == 0:
            return True
        return False
                
        

        


        
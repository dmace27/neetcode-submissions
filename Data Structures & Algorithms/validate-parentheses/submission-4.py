class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        m = {')' : '(', '}' : '{', ']' : '['}

        for i in s:
            # if i is in the dictionary -> it is an end brace
            # take it out of the stack
            if i in m:
                if stack and stack[-1] == m[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        

        if stack:
            return False
        else:
            return True
        

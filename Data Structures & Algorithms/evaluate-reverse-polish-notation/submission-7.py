class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        
        for i in range(len(tokens)):
            if tokens[i] not in "+-*/":
                stack.append(tokens[i])
            else:
                second = int(stack.pop())
                first = int(stack.pop())
                if tokens[i] == "+":
                    new = first + second
                    stack.append(new)
                elif tokens[i] == "-":
                    new = first - second
                    stack.append(new)
                elif tokens[i] == "*":
                    new = second * first
                    stack.append(new)
                elif tokens[i] == "/":
                    new = int(first / second)
                    stack.append(new)
            

        last = int(stack.pop())
        return last
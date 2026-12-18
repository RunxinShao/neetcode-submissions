class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for string in tokens:
            if stack and string == '+':
                val  = stack.pop()
                stack.append(stack.pop() + val)
            elif stack and string == '*':
                val  = stack.pop()
                stack.append(stack.pop() * val)
            elif stack and string == '-':
                val  = stack.pop()
                stack.append(stack.pop() - val)
            elif stack and string == '/':
                val  = stack.pop()
                stack.append(int(stack.pop() / val))
            else:
                stack.append(int(string))
        return int(stack[-1])
                
                
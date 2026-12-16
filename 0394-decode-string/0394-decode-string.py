class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        
        for i in s:
            if i != ']':
                stack.append(i)
            else:
                # Extract the encoded substring inside the brackets
                substr = ''
                while stack[-1] != '[':
                    substr = stack.pop() + substr
                
                # Pop the opening bracket '['
                stack.pop()
                
                # Extract the repetition count k
                k = ''
                while stack and stack[-1].isdigit():
                    k = stack.pop() + k
                
                # Push the repeated substring back into the stack
                stack.append(int(k) * substr)
                
        return "".join(stack)
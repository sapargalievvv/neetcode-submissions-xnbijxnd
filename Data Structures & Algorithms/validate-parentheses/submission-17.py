class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        closing_brackets = {
            "}": "{",
            ")": "(",
            "]": "["
        }

        for b in s: 
            print(stack)
            if b in closing_brackets and stack:
                if stack and closing_brackets[b] != stack[-1]:
                    return False
                else:
                    stack.pop()
            else: 
                stack.append(b)

        return not stack 
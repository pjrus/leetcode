class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        charDict = {"}": "{", ")" : "(", "]" : "["}

        i = 0
        while i < len(s):
            if s[i] in ["(", "[", "{"]:
                stack.append(s[i])
            else:
                if len(stack) != 0 and charDict[s[i]] == stack[-1]:
                    stack.pop()
                else:
                    return False

            i+=1
        return len(stack) == 0

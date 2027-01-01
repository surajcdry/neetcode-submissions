class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        myDict = {")": "(", "}": "{", "]": "["}

        for c in s:
            if c in myDict:
                if stack and stack[-1] == myDict[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return True if not stack else False
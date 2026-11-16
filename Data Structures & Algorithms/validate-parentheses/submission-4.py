class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for char in s:
            if char not in "{}()[]":
                return False
            
            if char in "{([":
                stack.append(char)
            else:
                if not stack:
                    return False
                curr = stack.pop()
                temp = curr + char
                if temp not in ["{}", "()", "[]"]:
                    return False
                else:
                    continue

        return len(stack) == 0

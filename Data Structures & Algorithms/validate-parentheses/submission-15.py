class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque()

        pairs = {
            ")": "(",
            "]": "[",
            "}": "{"
        }

        for p in s:
            if p in ('(', '{', '['):
                stack.append(p)
            elif p in pairs:
                if not stack or stack.pop() != pairs[p]:
                    return False
            else:
                return False # not a parentheses

        if not stack:
            return True
        else:
            return False
class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque()

        for p in s:
            if p in ('(', '{', '['):
                stack.append(p)
                continue
            elif p in (')', '}', ']'):
                if stack:
                    popped = stack.pop()
                else:
                    return False
                if (p == ')' and popped == '(') or (p == '}' and popped == '{') or (p == ']' and popped == '['):
                    continue
                else:
                    return False
            else:
                return False # not a parentheses

        if not stack:
            return True
        else:
            return False
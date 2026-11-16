class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        for i in range(len(s)):
            c = set()
            for j in range(i, len(s)):
                if s[j] in c:
                    break
                c.add(s[j])
            res = max(res, len(c))
        return res
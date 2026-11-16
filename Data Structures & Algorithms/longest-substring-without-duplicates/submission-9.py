class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        c = set()
        l = 0
        for r in range(len(s)):
            while s[r] in c:
                c.remove(s[l])
                l += 1
            c.add(s[r])
            res = max(res, len(c))
        return res
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        cset = set()
        l, r = 0, 0
        for i in range(len(s)):
            while s[r] in cset:
                cset.remove(s[l])
                l += 1
            cset.add(s[r])
            r += 1
            res = max(res, len(cset))

        return res
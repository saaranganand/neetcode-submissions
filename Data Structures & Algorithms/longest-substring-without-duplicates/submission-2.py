class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0

        for i in range(len(s)):
            cset = set()
            for j in range(i, len(s)):
                if s[j] in cset:
                    break
                cset.add(s[j])
            res = max(res, len(cset))

        return res
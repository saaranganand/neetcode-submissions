class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        
        l = 0
        r = len(s) - 1
        
        while l < r:
            while l<r and not s[l].isalnum(): # check again to account for strings like "!!!"
                l += 1 # move l forward only if not alphaNum
            while l<r and not s[r].isalnum():
                r -= 1 # move r backward only if not alphaNum
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1

        return True
class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        def removeNon(s) -> str:
            new = ''.join(char for char in s.lower() if char.isalnum())
            return new
        
        s2 = removeNon(s)
        for i in range(len(s2)):
            if s2[i] != s2[len(s2)-(i+1)]:
                return False
        
        return True;

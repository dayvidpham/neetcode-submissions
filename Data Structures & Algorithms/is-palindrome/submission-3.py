class Solution:
    def isPalindrome(self, s: str) -> bool:
        if len(s) == 1:
            return True

        s = s.lower()
        left = 0
        right = len(s)-1

        while left < right:
            restart = False
            if not s[left].isalnum():
                left += 1
                restart = True
            if not s[right].isalnum():
                right -= 1
                restart = True
            if restart:
                continue
            
            if s[left] != s[right]:
                return False

            left += 1
            right -= 1
            
        return True
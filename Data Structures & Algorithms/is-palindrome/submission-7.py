class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = s.replace(" ","")
        left = 0
        right = len(s) - 1
        while (left < right):
            while s[right].isalpha() is False and s[right].isdigit() is False:
                right -= 1
                if right < 0:
                    break
            while s[left].isalpha() is False and s[left].isdigit() is False:
                left += 1
                if left > right:
                    break
            if s[left] != s[right]:
                return False
            right -= 1
            left += 1
        return True
            
        
class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = s.replace(" ","")
        left = 0
        right = len(s) - 1
        while (left < right):
            while left < right and s[left].isdigit() is False and s[left].isalpha() is False:
                left += 1
            while right > left and s[right].isdigit() is False and s[right].isalpha() is False:
                right -= 1
            if s[right] != s[left]:
                return False
            left += 1
            right -= 1
        return True

            
        
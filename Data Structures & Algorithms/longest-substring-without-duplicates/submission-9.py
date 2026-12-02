class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        longest = 0
        left = 0
        right = 0
        while (right < len(s)):
            if s[right] in seen:
                while (s[right] in seen):
                    seen.remove(s[left])
                    left += 1
                seen.add(s[right])
            else:
                seen.add(s[right])
                longest = max(longest, len(seen))
            right += 1
            
        return longest

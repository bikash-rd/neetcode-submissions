class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        long_len = 0
        left = 0
        for right in range(len(s)):
            if s[right] in seen and seen[s[right]] >= left:
                left = seen[s[right]] + 1
            seen[s[right]] = right
            long_len = max(long_len,right-left+1)
        return long_len




        
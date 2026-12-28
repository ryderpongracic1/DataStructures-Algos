class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        seen = {} # char -> last idx char appeared
        left = 0

        for right in range(len(s)):
            char = s[right]

            # on repeat: earliest valid starting point is 1 pos after prev occurrence
            if char in seen:
                # jump left ptr to correct position
                left = max(left, seen[char] + 1)

            seen[char] = right

            res = max(res, right - left + 1)

        return res
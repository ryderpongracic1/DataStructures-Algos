class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        seen = set()
        left = 0

        for right in range(len(s)):
            # clean window for new s[right]
            while s[right] in seen:
                # remove s[left] until it clears right's char
                seen.remove(s[left])
                left += 1

            seen.add(s[right])
            res = max(res, right - left + 1)

        return res
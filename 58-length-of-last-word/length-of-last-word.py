class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        n = len(s)

        right = n - 1

        # move right before trailing whitespace
        while right >= 0 and s[right] == ' ':
            right -= 1

        # right is at the end of the last word
        left = right

        # move left to the start of the last word
        while left >= 0 and s[left] != ' ':
            left -= 1
        
        # left is at the whitespace before the last word

        return right - left

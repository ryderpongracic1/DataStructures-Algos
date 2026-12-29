class Solution:
    def isValid(self, s: str) -> bool:
        match = {')': '(', ']': '[', '}': '{'}
        stack = []

        for char in s:
            # open parenthesis: save to match later
            if char not in match:
                stack.append(char)
                continue
            
            # closed parenthesis: check most recently seen open parenthesis
            if not stack or stack[-1] != match[char]:
                return False

            # remove matched open parenthesis
            stack.pop()

        # empty stack = all chars matched
        return not stack
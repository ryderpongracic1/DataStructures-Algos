class Solution:
    def romanToInt(self, s: str) -> int:
        roman = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}

        num = 0

        i = 0
        while i < len(s):
            char = s[i]

            # no subtraction case
            if char != 'I' and char != 'X' and char != 'C':
                num += roman[char]
                i += 1

            elif char == 'I':
                # I at end of string OR I is not a subtraction case
                if i >= len(s) - 1 or s[i + 1] != 'V' and s[i + 1] != 'X':
                    num += roman[char]
                    i += 1
                # IV = 4
                elif s[i + 1] == 'V':
                    num += 4
                    i += 2 # skip processing V
                # IX = 9
                elif s[i + 1] == 'X':
                    num += 9
                    i += 2
            
            elif char == 'X':
                if i >= len(s) - 1 or s[i + 1] != 'L' and s[i + 1] != 'C':
                    num += roman[char]
                    i += 1
                elif s[i + 1] == 'L':
                    num += 40
                    i += 2
                elif s[i + 1] == 'C':
                    num += 90
                    i += 2
            
            elif char == 'C':
                if i >= len(s) - 1 or s[i + 1] != 'D' and s[i + 1] != 'M':
                    num += roman[char]
                    i += 1
                elif s[i + 1] == 'D':
                    num += 400
                    i += 2
                elif s[i + 1] == 'M':
                    num += 900
                    i += 2

        return num

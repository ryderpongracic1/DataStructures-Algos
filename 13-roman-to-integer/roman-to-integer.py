'''
Add roman[char] for all symbols except when
 a smaller number appears before a larger number: IV = 4

When smaller num appears before larger, subtract it & proceed:
* IV = -1 + 5 = 4
* IX = -1 + 10 = 9
* XL = -10 + 50 = 40
...
* CM = -100 + 1000 = 90
Reaches same end value

'''
class Solution:
    def romanToInt(self, s: str) -> int:
        roman = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        n = len(s)

        num = 0

        for i, char in enumerate(s):
            # case I before V/X, X before L/C, C before D/M
            # e.g. s[i] smaller than s[i + 1]
            if i < n - 1 and roman[char] < roman[s[i + 1]]:
                num -= roman[char]
            else:
                num += roman[char]

        return num
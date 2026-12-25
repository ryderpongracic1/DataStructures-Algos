class Solution:
    def intToRoman(self, num: int) -> str:
        roman = [(1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'), (100, 'C'),
            (90, 'XC'), (50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'),
            (4, 'IV'), (1, 'I')]
        
        s = []

        # ptr to track which roman symbol we're checking
        i = 0

        while num > 0:
            val, symbol = roman[i]

            # 101 -> CI
            # save roman of first val <= num
            if num >= val:
                num -= val
                s.append(symbol)

            else: # num < val
                # advance to next roman symbol
                i += 1

        return ''.join(s)
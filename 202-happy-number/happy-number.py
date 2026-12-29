class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        while n not in seen:
            seen.add(n)

            num = 0
            while n > 0:
                num += (n % 10) ** 2
                n //= 10

            if num == 1:
                return True

            n = num

        return n == 1
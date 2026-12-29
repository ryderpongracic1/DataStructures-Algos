class Solution:
    def isHappy(self, n: int) -> bool:
        def next_num(x):
            total = 0
            while x > 0:
                x, digit = divmod(x, 10)
                total += digit * digit
            return total

        slow = n
        fast = next_num(n)

        while fast != 1 and fast != slow:
            slow = next_num(slow)
            fast = next_num(next_num(fast)) # next_num(fast); next_num(fast)
        
        return fast == 1
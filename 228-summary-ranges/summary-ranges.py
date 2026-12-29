class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        if not nums:
            return []

        ranges = []

        i = 0
        while i < len(nums):
            num = nums[i]
            num2 = None

            # a range must have consecutive numbers
            j = i + 1
            while j < len(nums) and nums[j] - j + i == num:
                num2 = nums[j]
                j += 1
            
            # range does not exist
            if num2 is None:
                ranges.append(f'{num}')

            # range exists: j advanced past its initial val (i + 1)
            else: # j - 1 > i
                # num2 = nums[j - 1]
                ranges.append(f'{num}->{num2}')

            # advance i to idx that broke while loop
            i = j

        return ranges

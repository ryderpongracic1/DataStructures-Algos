class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        res = 0

        nums = set(nums)

        for num in nums:

            # could be the start of a sequence: [1,2,10,11] only 1 & 10 can start
            if num - 1 not in nums:
                curr = num
                while curr in nums:
                    curr += 1
                res = max(res, curr - num)

        return res
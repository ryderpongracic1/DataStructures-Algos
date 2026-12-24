class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        idx = 0 # write pointer: next position to place a unique element
        seen = set() # condition check

        # i: read pointer: searches for unique elements
        for i, num in enumerate(nums):
            if num not in seen:
                nums[idx] = nums[i]
                seen.add(num)
                idx += 1

        return idx
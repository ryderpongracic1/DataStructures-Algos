class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        idx = 0 # write ptr: next position to place valid element

        for i in range(len(nums)):
            # idx < 2: idx = 0 & 1 must be valid
            # nums is sorted: duplicates are consecutive
            # allow 2 consecutive duplicates, any more is invalid
            if idx < 2 or nums[i] != nums[idx - 2]:
                nums[idx] = nums[i]
                idx += 1
        
        return idx
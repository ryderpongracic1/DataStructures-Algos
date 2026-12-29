class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        n = len(nums)
        ranges = []

        i = 0 # beginning of current range

        while i < n:
            j = i + 1 # candidate for extending the range

            # num is consecutive with its prev neighbor
            while j < n and nums[j] == nums[j - 1] + 1:
                j += 1
            # j points to first element outside the range

            # range contains single element
            if j == i + 1:
                ranges.append(str(nums[i]))
            else:
                ranges.append(f'{nums[i]}->{nums[j - 1]}')

            i = j

        return ranges
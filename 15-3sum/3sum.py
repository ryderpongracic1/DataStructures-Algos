class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        nums.sort()
        res = []

        for i in range(n):
            # skip duplicate i: nums is sorted so advance to the first unique val
            # 
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            target = -nums[i]
            left = i + 1
            right = n - 1
            while left < right:
                curr = nums[left] + nums[right]
                if curr > target:
                    right -= 1
                elif curr < target:
                    left += 1
                else: # curr == target
                    res.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1

                    # skip duplicate left: advance to next unique val
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

        return res
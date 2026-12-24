'''
1) Reverse entire array: swaps position of contiguous sections 
    & reverses internal ordering of each section
2) Reverse first k elements: fix ordering of first section
3) Reverse remaining n - k elements: fix ordering of other section
'''
class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k = k % n

        def reverse(left, right):
            while left < right:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1

        # 1) Reverse entire array
        reverse(0, n - 1)

        # 2) Reverse first k elements
        reverse(0, k - 1)

        # 3) Reverse remaining n - k elements
        reverse(k, n - 1)
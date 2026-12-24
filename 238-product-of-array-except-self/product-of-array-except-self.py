class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        answer = [1] * n

        # left[i] = prod of subarray nums[:i] EXCLUDES i
        left = [1] * n
        for i in range(1, n):
            left[i] = nums[i - 1] * left[i - 1]

        # right[i] = prod of subarray nums[i + 1:] EXCLUDES i
        right = [1] * n
        for i in range(n - 2, -1, -1):
            right[i] = right[i + 1] * nums[i + 1]

        # answer[i] = prod of nums[:i] * prod of nums[i + 1:]
        for i in range(n):
            answer[i] = left[i] * right[i]

        return answer

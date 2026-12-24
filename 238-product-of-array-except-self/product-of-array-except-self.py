class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        answer = [1] * n

        # left[i] = product of subarray nums[:i + 1]
        left = [1] * n
        left[0] = nums[0]
        for i in range(1, n):
            left[i] = nums[i] * left[i - 1]
        
        # right[i] = product of subarray [i:]
        right = [1] * n
        right[n - 1] = nums[n - 1]
        for i in range(n - 2, -1, -1):
            right[i] = nums[i] * right[i + 1]

        # prod of all elements except i: prod( nums[:i] ) * prod( nums[i + 1:] )
        for i in range(n):
            if i == 0:
                # prod of subarray nums[1:] excludes 0
                answer[i] = right[i + 1]

            elif i == n - 1:
                # prod of subarray nums[:n - 1] excludes last idx
                answer[i] = left[i - 1]
            else:
                # prod( nums[: i] ) * prod( nums[i + 1:] ) excludes i
                answer[i] = left[i - 1] * right[i + 1]

        return answer
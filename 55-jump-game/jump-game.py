class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n = len(nums)
        target = n - 1

        # loop backwards to reach target idx
        for i in range(n - 2, -1, -1):
            # is target reachable from curr idx jump?
            if nums[i] + i >= target:
                # update target: we can reach target from current idx
                target = i

        # reachable from idx 0
        return target == 0
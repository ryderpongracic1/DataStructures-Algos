from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        res = []
        window = deque()
        # indices of strictly decreasing corresponding values
        # window[0] stores max of current window

        for i in range(len(nums)):
            # evict current idxs that are less than curr
            while window and nums[window[-1]] <= nums[i]:
                window.pop()

            window.append(i)

            # evict idx outside of window
            if window[0] < i + 1 - k:
                window.popleft()

            # save max once window-size reached
            if i + 1 >= k:
                # max is window's top idx
                res.append(nums[window[0]])

        return res

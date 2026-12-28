class Solution:
    def maxArea(self, height: list[int]) -> int:
        water = 0
        left = 0
        right = len(height) - 1

        while left < right:
            # water area is bound by shorter bar
            curr = (right - left) * min(height[left], height[right])

            water = max(water, curr)

            # search for a better lower bound
            if height[left] > height[right]:
                right -= 1
            else:
                left += 1

        return water
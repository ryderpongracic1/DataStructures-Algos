class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)

        leftmax = [0] * n # leftmax[i] = highest bar that's left of i
        leftmax[0] = height[0]

        for i in range(1, n):
            leftmax[i] = max(leftmax[i - 1], height[i])
        
        rightmax = [0] * n # rightmax[i] = max bar that's right of i
        rightmax[n - 1] = height[n - 1]

        for i in range(n - 2, -1, -1):
            rightmax[i] = max(rightmax[i + 1], height[i])
        
        water = 0
        # water cannot be trapped around edges
        for i in range(1, n - 1):
            trapped = min(leftmax[i], rightmax[i]) - height[i]
            water += max(trapped, 0)

        return water
class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        seen = {} # num -> last seen idx

        for i, num in enumerate(nums):
            if num in seen and abs(seen[num] - i) <= k:
                return True

            # save most recent idx since earlier versions did not satify
            seen[num] = i

        return False
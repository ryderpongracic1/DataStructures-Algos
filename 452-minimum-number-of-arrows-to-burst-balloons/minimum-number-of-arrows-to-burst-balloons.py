class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        # shoot arrow as far right as possible
        points.sort(key=lambda x: x[1])

        # shoot the first arrow at earliest ending balloon
        res = 1
        arrow = points[0][1]

        for i in range(1, len(points)):
            x1, x2 = points[i]

            # balloon does not intersect last arrow
            if x1 > arrow:
                res += 1
                arrow = x2

        return res
class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort()

        arrows = 1
        intersection_end = points[0][1]

        for start, end in points:

            # cannot be shared
            if start > intersection_end:
                # shoot another arrow
                arrows += 1
                intersection_end = end
            
            # share arrow
            else:
                # shrink common area
                intersection_end = min(intersection_end, end)

        return arrows
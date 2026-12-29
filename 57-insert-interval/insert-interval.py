class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        n = len(intervals)
        merged = []

        i = 0
        start, end = newInterval

        # Add intervals completely before newInterval
        while i < n and intervals[i][1] < start:
            merged.append(intervals[i])
            i += 1

        # overlapping interval: interval[0] <= end and start <= interval[1]

        # Merge overlapping intervals
        while i < n and intervals[i][0] <= end:
            start = min(start, intervals[i][0])
            end = max(end, intervals[i][1])
            i += 1

        # add the merged interval
        merged.append([start, end])

        # Add intervals completely after merged interval
        while i < n: # and intervals[i][0] > end
            merged.append(intervals[i])
            i += 1

        return merged
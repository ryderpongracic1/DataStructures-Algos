from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.cache = defaultdict(list) # key -> [(t0, v), (t1, val)]

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.cache[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.cache:
            return ''

        entries = self.cache[key]
        left = 0
        right = len(entries)

        # valid: timestamp_prev <= timestamp
        while left < right:
            mid = (left + right) // 2

            timestamp_prev = entries[mid][0]

            # invalid timestamp, search for better
            if timestamp_prev > timestamp:
                right = mid
            
            # valid timestamp, search for better
            else:
                left = mid + 1
            # on conclusion, left = first INVALID timestamp

        if left == 0:
            return ''

        return entries[left - 1][1]
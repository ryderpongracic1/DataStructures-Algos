from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ''

        best_len = float('inf')
        best_start = 0

        target = Counter(t)
        need = len(target)

        window = Counter()
        have = 0 # num distinct chars whose frequency is currently met

        left = 0
        for right in range(len(s)):
            char = s[right]

            # include extra chars
            window[char] += 1

            # char frequency is met
            # == instead of >= so that duplicates do not double-count
            if char in target and window[char] == target[char]:
                have += 1

            while have == need:
                # save best valid window
                if right - left + 1 < best_len:
                    best_len = right - left + 1
                    best_start = left

                # shrink left side
                left_char = s[left]
                window[left_char] -= 1

                # removing left_char drops below of required frequency
                if left_char in target and window[left_char] < target[left_char]:
                    have -= 1

                left += 1

        if best_len == float('inf'):
            return ''

        return s[best_start:best_start + best_len]
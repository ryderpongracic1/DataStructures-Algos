from collections import Counter
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(ransomNote) > len(magazine):
            return False

        remaining = Counter(ransomNote) # unmet chars
        need = len(remaining)

        for char in magazine:
            if char in remaining:
                remaining[char] -= 1
                if remaining[char] == 0:
                    need -= 1
                    if need == 0:
                        return True

        return need == 0
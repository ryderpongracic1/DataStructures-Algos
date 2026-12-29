from collections import Counter
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        target = Counter(ransomNote)
        letters = Counter()

        need = len(target)
        have = 0 # chars with needed frequency fully met

        for char in magazine:
            letters[char] += 1
            if char in target and letters[char] == target[char]:
                have += 1

            if need == have:
                return True

        return False
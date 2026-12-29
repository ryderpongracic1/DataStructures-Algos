class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        seen = {}
        for i in range(len(s)):
            char = s[i]
            if char in seen and seen[char] != t[i]:
                return False
            seen[char] = t[i]

        seen.clear()
        for i in range(len(t)):
            char = t[i]
            if char in seen and seen[char] != s[i]:
                return False
            seen[char] = s[i]
        
        return True
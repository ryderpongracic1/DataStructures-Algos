class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        sub = 0 # s ptr
        curr = 0 # t ptr

        while sub < len(s) and curr < len(t):
            if s[sub] == t[curr]:
                sub += 1 # advance sub on match
            curr += 1 # always advance curr

        # if sub has seen all chars in t in order, return true
        return sub == len(s)
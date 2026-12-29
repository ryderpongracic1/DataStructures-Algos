class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        s_to_t = {} # s[i] -> t[i]
        t_to_s = {} # t[i] -> s[i]

        for i in range(len(s)):
            # char in s previously mapped to a different char in t
            if s[i] in s_to_t and s_to_t[s[i]] != t[i]:
                return False

            # char in t previously mapped to a different char in s
            if t[i] in t_to_s and t_to_s[t[i]] != s[i]:
                return False

            # map char in one string to the other
            s_to_t[s[i]] = t[i]
            t_to_s[t[i]] = s[i]

        return True
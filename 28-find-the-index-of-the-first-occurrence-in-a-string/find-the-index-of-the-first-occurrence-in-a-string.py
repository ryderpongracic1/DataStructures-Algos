class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if not needle:
            return 0

        # lps[i] = len of longest prefix of needle[0:i]
        # that is also a suffix of needle[0:i]
        lps = [0] * len(needle)

        i = 1 # idx of lps being computed, lps[0] = 0
        prevLPS = 0 # len of prev longest prefix-suffix

        while i < len(needle):

            # match: extend prefix-suffix
            if needle[i] == needle[prevLPS]:
                prevLPS += 1
                lps[i] = prevLPS
                i += 1

            # mismatch where no prefix matches
            elif prevLPS == 0:
                lps[i] = 0
                i += 1
            
            # mismatch where prevLPS > 0
            else:
                # fall back to shorter candidate prefix
                prevLPS = lps[prevLPS - 1]
                # re-test needle[i] against shorter prefix

        i = 0 # haystack pointer
        j = 0 # needle pointer
        while i < len(haystack):

            # match: extend pointers
            if haystack[i] == needle[j]:
                i += 1
                j += 1

                # matched every char of j
                if j == len(needle):
                    return i - j

            elif j == 0:
                i += 1

            # mismatch where j > 0: some prefix has been matched
            else:
                # fall back to shorter prefix
                j = lps[j - 1]
        
        return -1
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        # frequency buckets for 26 letters
        chars = [0] * 26

        for c1, c2 in zip(s, t):

            # chars from s add 1 and chars from t minus 1
            chars[ord(c1) - ord('a')] += 1
            chars[ord(c2) - ord('a')] -= 1

        # anagram has equal frequency: +1 from s and -1 from t will match
        for freq in chars:
            if freq != 0:
                return False
        return True
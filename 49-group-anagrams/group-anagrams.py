from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:

        anagrams = defaultdict(list) # frequency tuple -> words
        for word in strs:
            chars = [0] * 26

            for char in word:
                chars[ord(char) - ord('a')] += 1

            anagrams[tuple(chars)].append(word)

        return list(anagrams.values())
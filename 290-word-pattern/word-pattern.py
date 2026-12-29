class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()

        if len(words) != len(pattern):
            return False

        word_to_char = {}
        char_to_word = {}

        for char, word in zip(pattern, words):

            # no char maps to multiple words
            if char in char_to_word and char_to_word[char] != word:
                return False

            # no word maps to multiple chars
            if word in word_to_char and word_to_char[word] != char:
                return False

            # establish mapping in both directions
            char_to_word[char] = word
            word_to_char[word] = char

        return True
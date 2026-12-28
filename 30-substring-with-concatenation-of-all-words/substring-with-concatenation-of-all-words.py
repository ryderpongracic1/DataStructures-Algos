from collections import Counter
class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:

        word_len = len(words[0])
        word_count = len(words)

        if len(s) < word_len * word_count:
            return []

        target = Counter(words)
        res = []

        # try all possible word-lenth alignments
        for offset in range(word_len):
            left = offset
            window = Counter() # seen frequency map
            count = 0 # num valid words currently in window

            # move through s in word-sized chunks
            for right in range(left, len(s) - word_len + 1, word_len):
                word = s[right:right + word_len]

                if word not in target:
                    # reset window & substring past the invalid word
                    window.clear()
                    count = 0
                    left = right + word_len
                    continue

                # word is valid
                window[word] += 1
                count += 1

                # too many copies: shrink window from left in steps of word_len
                while window[word] > target[word]:
                    left_word = s[left:left + word_len]
                    window[left_word] -= 1
                    count -= 1
                    left += word_len

                # while loop ensures no word excees its target count
                # window is an exact permutation of words
                if count == word_count:
                    res.append(left)

                    # advance left to continue search: handled by next loop
                    # left_word = s[left:left + word_len]
                    # window[left_word] -= 1
                    # count -= 1
                    # left += word_len

        return res
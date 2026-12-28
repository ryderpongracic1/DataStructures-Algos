class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        res = []

        i = 0
        while i < len(words):
            # 1. Greedily select words for current line
            j = i
            letters = 0

            while j < len(words):
                # mid width after adding this word:
                # letters + word length + mandatory spaces
                if letters + len(words[j]) + (j - i) > maxWidth:
                    break

                letters += len(words[j])
                j += 1

            # num words & spaces on current line
            num_words = j - i
            total_spaces = maxWidth - letters
            gaps = num_words - 1

            # 2. Construct current line with spaces

            # last line: left-justified
            if j == len(words):
                line = ' '.join(words[i:j])
                line += ' ' * (maxWidth - len(line))

            # single word: left-justified
            elif num_words == 1:
                line = words[i] + ' ' * total_spaces
            
            # multiple words: fully-justified
            else:
                spaces = total_spaces // gaps
                extra = total_spaces % gaps
                line = ''

                for k in range(gaps):
                    line += words[i + k]

                    # leftmost gap gets extra spaces
                    line += ' ' * (spaces + (1 if extra > k else 0))

                line += words[j - 1]

            res.append(line)
            i = j # advance to the next line
        return res
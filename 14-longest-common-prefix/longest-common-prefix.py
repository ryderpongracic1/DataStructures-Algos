class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        strs.sort() # first & last str are most different
        prefix = [] # prefix must be shared in first & last

        # only need to compare 2 strings
        first = strs[0]
        last = strs[-1]

        for i in range(min(len(first), len(last))):
            # no match: prefix stops here
            if first[i] != last[i]:
                break

            # else match: prefix at i is valid
            prefix.append(first[i])
        
        return ''.join(prefix)
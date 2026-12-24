class Solution:
    def hIndex(self, citations: list[int]) -> int:
        citations.sort(reverse=True)
        # process papers in decreasing order
        # papers left of idx i will have AT LEAST as many citations as citations[i]

        h = 0

        for i, c in enumerate(citations):

            # citations[0:i] (all previous papers)
            # have each been cited at least c times 
            if c >= i + 1:
                # save number of papers cited at least c times
                h = i + 1

            # there will never be papers with enough citations to support a better h
            else:
                break

        return h
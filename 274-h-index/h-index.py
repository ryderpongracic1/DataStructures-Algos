class Solution:
    def hIndex(self, citations: list[int]) -> int:
        n = len(citations)
        # h is bounded by n: 0 <= h <= n
        # citations = [200, 4, 1] is equivalent to [3, 3, 1]
        # citations[i] = min(c, n) is ideal for bucket counting

        buckets = [0] * (n + 1) # buckets[h] = num papers with h citations

        # frequency buckets
        for c in citations:
            # citations [3, 0, 5, 1, 6] -> capped [3, 0, 5, 1, 5]
            buckets[min(c, n)] += 1
            # frequency count: [h=0: 1, h=1: 1, ..., h=5: 2]

        papers = 0 # total num papers with at least h citations

        for h in range(n, -1 , -1):
            papers += buckets[h]

            # have seen enough papers with at least h citations
            if papers >= h:
                # rev search: optimal solution found
                return h
        
        return 0
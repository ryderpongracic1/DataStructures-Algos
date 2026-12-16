import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # size-k min heap: stores k MOST frequent nums
        # min frequency bubbles to heap[0]
        heap = []

        frequencies = {} # num -> frequency
        for num in nums:
            frequencies[num] = 1 + frequencies.get(num, 0)

        for num, freq in frequencies.items():
            if len(heap) < k:
                heapq.heappush(heap, (freq, num))
            else: # len >= k
                heapq.heappushpop(heap, (freq, num))


        res = []
        for _, num in heap:
            res.append(num)
        
        return res
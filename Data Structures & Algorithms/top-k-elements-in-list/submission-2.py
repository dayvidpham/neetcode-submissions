from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = Counter(nums)
        freqs = [(val, key) for key, val in freqs.items()]
        heapq.heapify(freqs)
        while len(freqs) > k:
            heapq.heappop(freqs)
        freqs = [key for val, key in freqs]
        return freqs
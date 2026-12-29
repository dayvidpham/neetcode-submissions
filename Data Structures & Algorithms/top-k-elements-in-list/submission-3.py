from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = [num for num, _ in Counter(nums).most_common(k)]
        return freqs
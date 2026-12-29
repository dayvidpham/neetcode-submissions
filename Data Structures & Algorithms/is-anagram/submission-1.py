from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_counts = Counter(s)
        for char in t:
            s_counts[char] -= 1
        result = [v == 0 for _, v in s_counts.items()]
        return all(result)
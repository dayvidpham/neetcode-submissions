from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_counts = Counter(s)
        for char in t:
            s_counts[char] -= 1
        for char, count in s_counts.items():
            if count != 0:
                return False
        return True
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        key = [0 for _ in range(26)]
        groups = dict()
        for s in strs:
            for c in s:
                key[ord(c) - ord('a')] += 1
            
            key_ = tuple(key)
            group = groups.setdefault(key_, [])
            group.append(s)
            for i in range(26):
                key[i] = 0

        return list(groups.values())
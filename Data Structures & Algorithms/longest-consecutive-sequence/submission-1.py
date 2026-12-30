class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        mp = {}   # boundary value -> length of its sequence
        res = 0

        for num in nums:
            if num in mp:                  # skip duplicates
                continue

            left = mp.get(num - 1, 0)      # length of run ending at num - 1
            right = mp.get(num + 1, 0)     # length of run starting at num + 1
            length = left + right + 1

            mp[num] = length               # marks num as seen
            mp[num - left] = length        # left boundary of merged run
            mp[num + right] = length       # right boundary of merged run
            res = max(res, length)

        return res
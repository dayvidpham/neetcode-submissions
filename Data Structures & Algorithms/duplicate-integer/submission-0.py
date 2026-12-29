class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        N = len(nums)
        seen = set(nums)
        if len(seen) < N:
            return True
        return False
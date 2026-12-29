class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        residuals = dict()
        for i, num in enumerate(nums):
            if num in residuals:
                return [residuals[num], i]
            residuals[target-num] = i
        return [-1,-1]

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        if n == 2:
            return [nums[1], nums[0]]

        output = [0 for _ in nums]
        prefix = [1 for _ in nums]
        suffix = [1 for _ in nums]
        for i in range(1, n):
            prefix[i] = prefix[i-1] * nums[i-1]
        for j in range(n-2, -1, -1):
            suffix[j] = suffix[j+1] * nums[j+1]
        
        for i, x in enumerate(nums):
            output[i] = prefix[i] * suffix[i]
        
        
        return output
        


        
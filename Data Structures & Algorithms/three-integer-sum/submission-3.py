class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # return triplets that sum to 0, indices all need to be distinct (no combinations or reusing one element twice)
        # no duplicate triplets, but can be in any order: signals that I need to sort to ensure single-usage ordering

        # 1. sort, set anchor, then l as leftmost in window and r as rightmost
        nums.sort()
        results = []
        prevx = None
        for i, x in enumerate(nums[:-2]):
            if prevx == x:
                continue
            l = i+1
            
            r = len(nums)-1
            while l < r:
                add = x+nums[l]+nums[r]
                if add == 0:
                    results.append([x,nums[l],nums[r]])
                    l += 1
                    r -= 1
                    while nums[l-1] == nums[l] and l < r:
                        l += 1
                if add < 0:
                    l += 1
                elif add > 0:
                    r -= 1
            prevx = x
        return results
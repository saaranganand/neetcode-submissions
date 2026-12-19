class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums == []:
            return 0

        nums.sort()

        res, curr, streak = 0, nums[0], 0
        
        i = 0
        while i < len(nums):
            if curr != nums[i]: # doesnt match expected number
                curr = nums[i]
                streak = 0
            while i < len(nums) and nums[i] == curr: # matches expected number, while() skips duplicates
                i += 1
            
            streak += 1 # found expected no.
            curr += 1 # next number to be expected
            res = max(res, streak)
        
        return res
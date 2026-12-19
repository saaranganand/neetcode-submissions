class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        res = 0

        for num in nums:
            if (num-1) not in numSet: # start of seq? (no left neighbour)
                len = 0
                while (num+len) in numSet: # keep checking consecutive
                    len += 1
                
                # num+len not in set anymore (no right neighbour)
                res = max(res, len)

        return res
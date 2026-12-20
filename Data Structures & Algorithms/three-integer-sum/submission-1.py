class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []

        nums.sort()

        for i, a in enumerate(nums):
            if a > 0: # then all 3 nos. will be pos
                break # 3 pos nos. wont add to 0

            if i > 0 and a == nums[i-1]: # skip duplicates for first no.
                continue

            l = i+1
            r = len(nums)-1

            while l < r:
                thrS = a + nums[l] + nums[r]

                if thrS > 0:
                    r -= 1
                if thrS < 0:
                    l += 1
                if thrS == 0:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1

                    # skip duplicates
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                    # while l < r and nums[r] == nums[r+1]:
                    #     r -= 1
        return res
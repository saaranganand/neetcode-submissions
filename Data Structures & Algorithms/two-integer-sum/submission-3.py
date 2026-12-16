class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res = []
        map = {}

        for idx, ele in enumerate(nums):
            map[ele] = idx

        for idx, ele in enumerate(nums):
            complement = target - ele
            if complement in map and map[complement] != idx:
                res = [idx, map[complement]]
                break
        return res
        
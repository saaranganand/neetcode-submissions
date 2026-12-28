class Solution:
    def width(self, idx1, idx2) -> int:
        return abs(idx1-idx2)

    def height(self, val1, val2) -> int:
        return min(val1, val2)
        
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights)-1
        res = 0

        while l<r:
            area = self.width(l, r) * self.height(heights[l], heights[r])
            res = max(res, area)
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1

        return res
        
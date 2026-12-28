class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # find width (gap between the two) and min(height of two) and w * h

        ans = 0
        l, r = 0, len(heights) - 1

        while l < r:
            area = (r - l) * min(heights[l], heights[r])
            ans = max(ans, area)

            # move the smaller height pointer
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

        return ans
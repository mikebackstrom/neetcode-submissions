class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        most = (r - l)*min(heights[r],heights[l])
        while l < r:
            if heights[l] < heights[r]:
                l += 1
            elif heights[l] > heights[r]:
                r -= 1
            elif heights[l] == heights[r]:
                l += 1
            newmost = (r - l)*min(heights[r],heights[l])
            if newmost > most:
                most = newmost
        return most
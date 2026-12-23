class Solution:
    def maxArea(self, heights: List[int]) -> int:
       # find the tallest and the most of amount of water

       # keep count of max areas and l max and r max and iterate through all
       # whatever is shorter will move l and r until it crosses

       area_max = 0

       l, r = 0, len(heights) - 1

       while l < r:
        h = min(heights[l], heights[r])
        area = h * (r - l)
        area_max = max(area_max, area)
        if heights[l] <= heights[r]:
            l += 1
        else:
            r -= 1
        
       return area_max
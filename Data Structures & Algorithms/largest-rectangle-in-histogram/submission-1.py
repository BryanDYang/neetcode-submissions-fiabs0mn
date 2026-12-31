class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # we'll keep the hights extending to the right and whenever
        # there's a decreasing height, from the top of the stack, then we'll pop
        # and calculate the height and compare to the max height
        # when we finish with increasing order of stack heights, we'll iterate to 
        # calc maxArea

        maxArea = 0
        stack = [] # storing (i, h)

        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                maxArea = max(maxArea, height * (i - index))
                start = index
            stack.append((start, h))

        for i, h in stack:
            maxArea = max(maxArea, h * (len(heights) - i))

        return maxArea

        



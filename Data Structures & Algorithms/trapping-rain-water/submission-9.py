class Solution:
    def trap(self, height: List[int]) -> int:
        w, maxL, maxR = 0, 0, 0
        l, r = 0, len(height) - 1

        while l < r:
            maxL = max(maxL, height[l])
            maxR = max(maxR, height[r])

            if maxL < maxR:
                w += max(maxL - height[l], 0)
                l += 1

            else:
                w += max(maxR - height[r], 0)
                r -= 1
        
        return w
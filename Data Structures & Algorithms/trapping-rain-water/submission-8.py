class Solution:
    def trap(self, height: List[int]) -> int:
        maxLeft, maxRight = [0] * len(height), [0] * len(height)
        maxL, maxR = 0, 0
        res = [0] * len(height) 

        for i in range(len(height)):
            maxL = max(maxL, height[i])
            maxLeft[i] = maxL
        
        for j in range(len(height) - 1, -1, -1):
            maxR = max(maxR, height[j])
            maxRight[j] = maxR

        for k in range(len(height)):
            w = min(maxLeft[k],maxRight[k]) - height[k]
            res[k] = max(w, 0)

        return sum(res)
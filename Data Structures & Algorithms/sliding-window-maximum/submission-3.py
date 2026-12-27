class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []
        q = collections.deque()
        l = r = 0

        while r < len(nums):
            while q and nums[r] > nums[q[-1]]:
                q.pop()
            q.append(r)

            if l > q[0]:
                q.popleft()

            if r + 1 >= k:
                output.append(nums[q[0]])
                l += 1 
            r += 1
        
        return output

# approach
# [1, 2, 1, 0, 4, 2, 6] where k = 3
#              l 
#                    r

# deque = [4, 2]
# res = [2, 2, 4, 4, 6]
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # 2 sum and 2 sum II appraoch
        # iterating through the first pointer than 2 pointers l and r
        nums.sort()
        target = 0
        res = []

        for i in range(len(nums) - 2):
            if nums[i] > 0:
                break

            if i > 0 and nums[i] == nums[i - 1]:
                continue 
            l, r = i + 1, len(nums) - 1

            while l < r :
                total = nums[i] + nums[l] + nums[r]

                if total == target:
                    res.append([nums[i], nums[l], nums[r]])
                    l, r = l + 1, r - 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                    while l < r and nums[r] == nums[r + 1]:
                        r -= 1
                elif total < target:
                    l += 1
                else:
                    r -= 1
        
        return res
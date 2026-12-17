class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # change nums in-place by removing val from the list
        k = 0 

        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        
        return k

class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge(arr, l, m, r):
            # merge 
            # preserve left and right arrays
            left, right = arr[l:m+1], arr[m+1:r+1]

            # 3 pointers to use left arr, right arr, and original arr
            i = l   # keeping l since we want to start where we need to merge
            j, k = 0, 0   # starting point

            # replace the original arr with
            # correct order
            while j < len(left) and k < len(right):
                if left[j] <= right[k]:
                    arr[i] = left[j]
                    j += 1

                else:
                    arr[i] = right[k]
                    k += 1
                i += 1

            # compare both array to make sure
            # all the elements are added after one list is exhausted
            while j < len(left):
                arr[i] = left[j]
                j += 1
                i += 1

            while k < len(right):
                arr[i] = right[k]
                k += 1
                i += 1

        def mergeSort(arr, l, r):
            # base case to return
            if l >= r:
                return
            # get the middle
            m = (l + r) // 2
            # merge sort left and right from the middle
            mergeSort(nums, l, m)
            mergeSort(nums, m + 1, r)
            # merge
            merge(nums, l, m, r)
            
        mergeSort(nums, 0, len(nums) - 1)


        return nums
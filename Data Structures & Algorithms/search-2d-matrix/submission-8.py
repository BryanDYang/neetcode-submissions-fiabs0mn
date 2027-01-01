class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # iterate the middle matrix if can't be find (l or r)
        # if index is l most then we go to the prev else next matrix
        # repeat until found or else false

        top, bot = 0, len(matrix) - 1

        while top <= bot:
            row = (top + bot) // 2
            if matrix[row][-1] < target :
                top = row + 1
            elif matrix[row][0] > target:
                bot = row - 1
            else:
                l, r = 0, len(matrix[0]) - 1
                while l <= r:
                    m = (l + r) // 2
                    if target > matrix[row][m]:
                        l = m + 1
                    elif target < matrix[row][m]:
                        r = m - 1
                    else:
                        return True
                return False
        return False
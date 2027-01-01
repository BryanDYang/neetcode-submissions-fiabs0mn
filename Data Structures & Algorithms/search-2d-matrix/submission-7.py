class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # iterate the middle matrix if can't be find (l or r)
        # if index is l most then we go to the prev else next matrix
        # repeat until found or else false

        r_top, r_bot = 0, len(matrix) - 1

        while r_top <= r_bot:
            r_mid = (r_top + r_bot) // 2
            if target < matrix[r_mid][0]:
                r_bot = r_mid - 1
            elif target > matrix[r_mid][-1]:
                r_top = r_mid + 1
            else:
                c_l, c_r = 0, len(matrix[0]) - 1
                while c_l <= c_r:
                    c_m = (c_l + c_r) // 2
                    if matrix[r_mid][c_m] < target:
                        c_l = c_m + 1
                    elif matrix[r_mid][c_m] > target:
                        c_r = c_m - 1
                    else:
                        return True
                return False
        return False